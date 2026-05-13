import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

def visualize_shares(shares):
    """
    Display the generated shares side by side for visual inspection.

    Args:
        shares (list): A list of PIL Image objects representing the shares.
    """
    num_shares = len(shares)
    fig, axes = plt.subplots(1, num_shares, figsize=(5 * num_shares, 5))

    if num_shares == 1:
        axes = [axes]  # Ensure axes is iterable even for one share

    for i, (ax, share) in enumerate(zip(axes, shares)):
        ax.imshow(share, cmap='gray', interpolation='nearest')
        ax.axis('off')
        ax.set_title(f"Share {i + 1}", fontsize=16)

    plt.tight_layout()
    plt.show()

def visualize_reconstruction(shares, reconstructed_image):
    """
    Display the shares and the reconstructed image side by side.

    Args:
        shares (list): A list of PIL Image objects representing the shares.
        reconstructed_image (PIL.Image.Image): The reconstructed image.
    """
    num_shares = len(shares)
    total_images = num_shares + 1  # Include the reconstructed image
    
    fig, axes = plt.subplots(1, total_images, figsize=(5 * total_images, 5))

    for i, (ax, share) in enumerate(zip(axes[:-1], shares)):
        ax.imshow(share, cmap='gray', interpolation='nearest')
        ax.axis('off')
        ax.set_title(f"Share {i + 1}", fontsize=16)

    # Display the reconstructed image in the last subplot
    axes[-1].imshow(reconstructed_image, cmap='gray', interpolation='nearest')
    axes[-1].axis('off')
    axes[-1].set_title("Reconstructed Image", fontsize=16)

    plt.tight_layout()
    plt.show()

def plot_share_histogram(shares):
    """
    Create histograms showing the distribution of pixel values in the shares.

    Args:
        shares (list): A list of PIL Image objects representing the shares.
    """
    fig, axes = plt.subplots(1, len(shares), figsize=(5 * len(shares), 5))

    for i, (ax, share) in enumerate(zip(axes, shares)):
        share_array = np.array(share).flatten()
        ax.hist(share_array, bins=2, color="blue", alpha=0.7, rwidth=0.85)
        ax.set_title(f"Pixel Distribution: Share {i + 1}", fontsize=14)
        ax.set_xlabel("Pixel Value")
        ax.set_ylabel("Frequency")
        ax.set_xticks([0, 255])
        ax.set_xticklabels(["Black", "White"])

    plt.tight_layout()
    plt.show()

# Example Usage (Uncomment for testing purposes):
# if __name__ == "__main__":
#     # Generate dummy shares for testing
#     dummy_shares = [Image.fromarray(np.random.randint(0, 2, (100, 100), dtype=np.uint8) * 255).convert("1") for _ in range(3)]
#     dummy_reconstructed = Image.fromarray(np.zeros((100, 100), dtype=np.uint8)).convert("1")

#     visualize_shares(dummy_shares)
#     visualize_reconstruction(dummy_shares, dummy_reconstructed)
#     plot_share_histogram(dummy_shares)