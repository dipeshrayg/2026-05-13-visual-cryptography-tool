import numpy as np
from PIL import Image
import os

def visual_cryptography(image_path, num_shares):
    """
    Generate visual cryptography shares from an input image.

    Args:
        image_path (str): The path to the input image.
        num_shares (int): The number of shares to generate.

    Returns:
        list: A list of PIL Image objects representing the shares.
    """
    if num_shares < 2:
        raise ValueError("Number of shares must be at least 2.")
    if not os.path.exists(image_path):
        raise FileNotFoundError(f'Image file not found at: {image_path}')

    # Load the input image and convert it to grayscale
    original_image = Image.open(image_path).convert("1")  # Convert to black and white
    width, height = original_image.size

    # Convert the image to a NumPy array
    original_array = np.array(original_image)

    # Initialize shares as NumPy arrays
    shares = [np.zeros((height, width), dtype=np.uint8) for _ in range(num_shares)]

    # Populate the shares
    for y in range(height):
        for x in range(width):
            pixel_value = original_array[y, x]

            # Randomly split the pixel value across shares
            random_values = np.random.randint(0, 2, size=num_shares - 1, dtype=np.uint8)
            cumulative_xor = np.bitwise_xor.reduce(random_values)
            final_value = pixel_value ^ cumulative_xor

            # Assign the pixel value to the last share to ensure correctness
            for i in range(num_shares - 1):
                shares[i][y, x] = random_values[i]
            shares[-1][y, x] = final_value

    # Convert NumPy arrays back to PIL Images
    share_images = [Image.fromarray(share * 255).convert("1") for share in shares]
    return share_images


def reconstruct_image(shares):
    """
    Reconstruct the original image from visual cryptography shares.

    Args:
        shares (list): A list of PIL Image objects representing the shares.

    Returns:
        PIL.Image: The reconstructed Image.
    """
    if len(shares) < 2:
        raise ValueError("At least two shares are required for reconstruction.")

    # Convert PIL Images to NumPy arrays
    share_arrays = [np.array(share) // 255 for share in shares]

    # Perform XOR operation across all shares
    reconstructed_array = np.bitwise_xor.reduce(share_arrays)

    # Convert the resulting array back to a PIL Image
    reconstructed_image = Image.fromarray(reconstructed_array * 255).convert("1")
    return reconstructed_image


def save_shares(shares, output_dir):
    """
    Save the generated shares to the specified directory.

    Args:
        shares (list): A list of PIL Image objects representing the shares.
        output_dir (str): The directory where the shares will be saved.

    Returns:
        list: A list of file paths for the saved share images.
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    file_paths = []
    for i, share in enumerate(shares):
        file_path = f"{output_dir}/share_{i + 1}.png"
        share.save(file_path, "PNG")
        file_paths.append(file_path)

    return file_paths


def process_user_image(image_path, num_shares, output_dir):
    """
    Process the user-uploaded image by generating visual cryptography shares.

    Args:
        image_path (str): The path to the user-uploaded image.
        num_shares (int): The number of shares to generate.
        output_dir (str): The directory to save the shares.

    Returns:
        dict: A dictionary containing the list of share file paths and the original image path.
    """
    # Step 1: Generate shares from the input image
    shares = visual_cryptography(image_path, num_shares)

    # Step 2: Save the shares
    share_paths = save_shares(shares, output_dir)

    return {
        "original_image": image_path,
        "share_paths": share_paths
    }


if __name__ == "__main__":
    # Example usage
    # image_path = "path_to_your_image.png"  # Updated path for testing, ensure an actual image
    # num_shares = 3
    output_dir = "output_shares"
    # Call this function directly via web interface instead.
