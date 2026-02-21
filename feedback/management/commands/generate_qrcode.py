import qrcode
from PIL import Image
from django.core.management.base import BaseCommand
from django.conf import settings
import os

class Command(BaseCommand):
    help = 'Generates a QR code image for the feedback form and saves it to static/images.'

    def handle(self, *args, **options):
        feedback_url = "/feedback/"  # The URL the QR code will point to
        qr_code_filename = "feedback_qr_code.png"
        
        # Ensure the static directory exists
        static_dir = os.path.join(settings.BASE_DIR, 'static', 'images')
        os.makedirs(static_dir, exist_ok=True)
        
        qr_code_path = os.path.join(static_dir, qr_code_filename)

        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
            border=4,
        )
        qr.add_data(feedback_url)
        qr.make(fit=True)

        img = qr.make_image(fill_color="black", back_color="white").convert('RGB')
        img.save(qr_code_path)

        self.stdout.write(self.style.SUCCESS(f'Successfully generated QR code to: {qr_code_path}'))
