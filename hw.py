import cv2
import numpy as np

def interactive_color_filters():
    # Load the image
    image_path = "exp.jpg"  # change this to your image name
    image = cv2.imread(image_path)

    if image is None:
        print("Error: Image not found!")
        return

    # Copy of original
    filtered = image.copy()

    # Intensity values for each color channel
    red_intensity = 1.0
    green_intensity = 1.0
    blue_intensity = 1.0

    print("""
Keyboard Controls:
-------------------------------------
r : Apply Red Tint
g : Apply Green Tint
b : Apply Blue Tint
+ : Increase Red Intensity
- : Decrease Blue Intensity
↑ : Increase Green Intensity
↓ : Decrease Green Intensity
s : Save the current image
o : Original Image
q : Quit
-------------------------------------
""")

    while True:
        # Apply current intensity changes
        tinted = image.copy().astype(np.float32)
        tinted[:, :, 2] *= red_intensity   # Red
        tinted[:, :, 1] *= green_intensity # Green
        tinted[:, :, 0] *= blue_intensity  # Blue

        tinted = np.clip(tinted, 0, 255).astype(np.uint8)
        cv2.imshow("Interactive Color Filters", tinted)

        key = cv2.waitKey(0) & 0xFF

        if key == ord('r'):
            red_intensity += 0.1
            print(f"🔴 Red Tint Applied. Red intensity = {red_intensity:.1f}")

        elif key == ord('g'):
            green_intensity += 0.1
            print(f"🟢 Green Tint Applied. Green intensity = {green_intensity:.1f}")

        elif key == ord('b'):
            blue_intensity += 0.1
            print(f"🔵 Blue Tint Applied. Blue intensity = {blue_intensity:.1f}")

        elif key == ord('+'):  # Increase red
            red_intensity += 0.1
            print(f"⬆️ Increased Red Intensity = {red_intensity:.1f}")

        elif key == ord('-'):  # Decrease blue
            blue_intensity = max(0, blue_intensity - 0.1)
            print(f"⬇️ Decreased Blue Intensity = {blue_intensity:.1f}")

        elif key == 82:  # Up arrow
            green_intensity += 0.1
            print(f"⬆️ Increased Green Intensity = {green_intensity:.1f}")

        elif key == 84:  # Down arrow
            green_intensity = max(0, green_intensity - 0.1)
            print(f"⬇️ Decreased Green Intensity = {green_intensity:.1f}")

        elif key == ord('o'):  # Show original
            red_intensity = green_intensity = blue_intensity = 1.0
            print("🔄 Reverted to Original Image")

        elif key == ord('s'):  # Save image
            filename = input("Enter filename to save (without extension): ")
            filename = filename.strip().replace(" ", "_")
            save_path = f"{filename}.jpg"
            cv2.imwrite(save_path, tinted)
            print(f"💾 Image saved as {save_path}")

        elif key == ord('q'):
            print("Exiting program...")
            break

        else:
            print("Invalid key! Try again.")

    cv2.destroyAllWindows()


# Run the program
interactive_color_filters()
