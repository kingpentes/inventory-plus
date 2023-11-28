from barcode import EAN13
from barcode.writer import ImageWriter
from PIL import Image
import matplotlib.pyplot as plt
# Generate barcode
barcode = EAN13('123456789012', writer=ImageWriter())

# Save barcode image
barcode.save('barcode.png')



# Load barcode image
barcode_image = Image.open('barcode.png')

# Display barcode image
plt.imshow(barcode_image)
plt.axis('off')
plt.show()
print("Barcode berhasil dibuat.")


