from django.shortcuts import render
from .models import QRcode
from django.core.files.storage import FileSystemStorage
from io import BytesIO
from django.core.files.base import ContentFile
from django.conf import settings
from pathlib import Path
from pyzbar.pyzbar import decode

import qrcode
from PIL import Image


# Create your views here.
def generate_qr(req):
    qr_image_url = None
    if req.method == 'POST':
        mobile_number = req.POST.get('mobile_number')
        data = req.POST.get('qr_data')
        # validate the mobile number
        if not mobile_number or len(mobile_number) != 10 or not mobile_number.isdigit():
            return render(req, 'scanner/generate.html',
                         {'error': 'Invalid mobile number'})
        
        # Generate the QRcode with data and mobile number
        qr_content = f"{data}|{mobile_number}"
        qr = qrcode.make(qr_content)
        qr_image_io = BytesIO()  # Create a Bytes stream
        # Save the QR code image to qr_image_io
        qr.save(qr_image_io, format='PNG')
        qr_image_io.seek(0)  # reset the position of the stream

        # Define the storage location for the qr code image
        qr_storage_path = settings.MEDIA_ROOT / 'qr_codes'
        qr_storage_path.mkdir(parents=True, exist_ok=True)  # Create directory if not exists
        
        fs = FileSystemStorage(location=qr_storage_path,
                             base_url='/media/qr_codes/')
        
        filename = f"{data}_{mobile_number}.png"
        qr_image_content = ContentFile(qr_image_io.read(),
                                     name=filename)
        file_path = fs.save(filename, qr_image_content)
        qr_image_url = fs.url(file_path)

        # Save the QR code data and mobile_number in the database
        QRcode.objects.create(data=data,
                            mobile_number=mobile_number)
        
    return render(req, 'scanner/generate.html', {'qr_image_url': qr_image_url})


def scan_qr(req):
    results = None
    if req.method == 'POST' and req.FILES.get('qr_image'):
        mobile_number = req.POST.get('mobile_number')
        qr_image = req.FILES['qr_image']
        # validate the mobile number
        if not mobile_number or len(mobile_number) != 10 or not mobile_number.isdigit():
            return render(req, 'scanner/scan.html',
                         {'error': 'Invalid mobile number'})
        
        # Save the uploaded image
        fs = FileSystemStorage()
        filename = fs.save(qr_image.name, qr_image)
        image_path = Path(fs.location) / filename

        try:
            # open the image and decode it
            image = Image.open(image_path)
            decoded_objects = decode(image)

            if decoded_objects:
                # get the data from the decoded object
                qr_content = decoded_objects[0].data.decode('utf-8').strip()
                print(f"QR Content: {qr_content}")  # Debug print
                
                qr_data, qr_mobile_number = qr_content.split('|')
                print(f"QR Data: {qr_data}, Mobile: {qr_mobile_number}")  # Debug print

                # check if the data exists in the QRcode with the provided mobile number
                qr_entry = QRcode.objects.filter(data=qr_data,
                                               mobile_number=qr_mobile_number).first()
                print(f"QR Entry found: {qr_entry}")  # Debug print

                if qr_entry and qr_mobile_number == mobile_number:
                    results = "Scan successful: Valid QR Code for the provided mobile number"

                    # delete the specific QR code from the Database
                    qr_entry_id = qr_entry.id  # Store ID for debug
                    qr_entry.delete()
                    print(f"Deleted QR entry with ID: {qr_entry_id}")  # Debug print

                    # delete the QR code image from the 'media/qr_codes' directory
                    qr_image_path = settings.MEDIA_ROOT / 'qr_codes' / f"{qr_data}_{qr_mobile_number}.png"
                    print(f"QR Image Path: {qr_image_path}")  # Debug print
                    
                    if qr_image_path.exists():
                        qr_image_path.unlink()
                        print("QR image deleted successfully")  # Debug print
                    else:
                        print("QR image file not found")  # Debug print

                else:
                    if not qr_entry:
                        results = "Scan Failed: QR code not found in database"
                    else:
                        results = f"Scan Failed: Mobile number mismatch. Expected: {qr_mobile_number}, Got: {mobile_number}"
            else:
                results = "No QR code detected in the Image."
        except Exception as e:
            results = f"Error processing the image: {str(e)}"
            print(f"Error: {e}")  # Debug print
        finally:
            # delete the uploaded image from the media folder
            if image_path.exists():
                image_path.unlink()
                print("Uploaded image deleted")  # Debug print

    return render(req, 'scanner/scan.html', {'results': results})