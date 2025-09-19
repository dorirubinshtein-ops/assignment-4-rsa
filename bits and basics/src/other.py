from PIL import Image
import numpy as np


def main():
    from PIL import Image
    import numpy as np
    im = Image.open("C:\\Users\\USER\\Downloads\\Bits and basics\\Task for students\\Task2\\secret-msg.png")

    im_rgb = im.convert("RGB")
    pixels = np.array(im_rgb)

    lsb_array = pixels & 1

    binary_string = []

    for r, g, b in zip(lsb_array[:, :, 0].flatten(), lsb_array[:, :, 1].flatten(), lsb_array[:, :, 2].flatten()):
        binary_string.append(str(r))
        binary_string.append(str(g))
        binary_string.append(str(b))

    binary_string = ''.join(binary_string)

    def binary_to_string(binary_str):
        chars = []
        for i in range(0, len(binary_str), 8):
            byte = binary_str[i:i + 8]
            if len(byte) == 8:
                chars.append(chr(int(byte, 2)))
        return ''.join(chars)

    result_string = binary_to_string(binary_string)

    print(result_string)


if __name__ == '__main__':
    main()
