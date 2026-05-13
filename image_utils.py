from PIL import Image
import os

def load_image(image_path):
    """
    Loads an image from the specified path.

    Args:
        image_path (str): The path to the image file.

    Returns:
        PIL.Image.Image: The loaded image.
    """
    try:
        image = Image.open(image_path)
        return image
    except FileNotFoundError:
        raise FileNotFoundError(f"The file at {image_path} was not found.")
    except IOError:
        raise IOError(f"The file at {image_path} is not a valid image.")


def save_share_images(shares, output_dir):
    """
    Saves a list of share images to the specified directory.

    Args:
        shares (list): A list of PIL Image objects representing the shares.
        output_dir (str): The directory where the share images will be saved.

    Returns:
        list: A list of file paths to the saved share images.
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    file_paths = []
    for i, share in enumerate(shares, start=1):
        file_name = f"share_{i}.png"
        file_path = os.path.join(output_dir, file_name)
        share.save(file_path, "PNG")
        file_paths.append(file_path)

    return file_paths


def generate_thumbnail(image, max_size=(128, 128)):
    """
    Generates a thumbnail for the given image.

    Args:
        image (PIL.Image.Image): The input image for which to generate a thumbnail.
        max_size (tuple): Maximum size for the thumbnail in (width, height).

    Returns:
        PIL.Image.Image: The thumbnail image.
    """
    if not isinstance(image, Image.Image):
        raise TypeError("Input must be a PIL Image instance.")

    thumbnail = image.copy()
    thumbnail.thumbnail(max_size, Image.ANTIALIAS)
    return thumbnail

# Example Usage (Uncomment for testing purposes):
# image = load_image('path_to_image.png')
# thumbnail = generate_thumbnail(image)
# thumbnail.show()
# shares = [Image.new('1', (100, 100), 1), Image.new('1', (100, 100), 0)]
# save_share_images(shares, './output')