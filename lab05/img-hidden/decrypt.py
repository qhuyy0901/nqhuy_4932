import sys
from PIL import Image

def decode_image(encoded_image_path):
    img = Image.open(encoded_image_path)
    width, height = img.size
    binary_message = ""
    
    # Bước 1: Trích xuất tất cả LSB từ ảnh
    for row in range(height):
        for col in range(width):
            pixel = img.getpixel((col, row))
            
            for color_channel in range(3):
                binary_message += format(pixel[color_channel], '08b')[-1]
    
    # Bước 2: Tìm delimiter '1111111111111110'
    delimiter = '1111111111111110'
    delimiter_index = binary_message.find(delimiter)
    
    if delimiter_index == -1:
        return "❌ Không tìm thấy message (không có delimiter)"
    
    # Cắt bỏ delimiter và phần sau
    binary_message = binary_message[:delimiter_index]
    
    # Bước 3: Chuyển binary sang text
    message = ""
    for i in range(0, len(binary_message), 8):
        byte = binary_message[i:i+8]
        if len(byte) == 8:
            char = chr(int(byte, 2))
            message += char
    
    return message

def main():
    if len(sys.argv) != 2:
        print("Usage: python decrypt.py <encoded_image_path>")
        return
    
    encoded_image_path = sys.argv[1]
    decoded_message = decode_image(encoded_image_path)
    print("Decoded message:", decoded_message)

if __name__ == "__main__":
    main()