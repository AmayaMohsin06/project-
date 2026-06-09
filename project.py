class ArtGallery:
    def __init__(self):
        self.artworks = []
        print("Art Gallery created!")

    def add_artwork(self, art):
        self.artworks.append(art)
        print(f"'{art}' added to gallery.")

    def remove_artwork(self, art):
        if art in self.artworks:
            self.artworks.remove(art)
            print(f"'{art}' removed from gallery.")
        else:
            print("Artwork not found!")

    def display_artworks(self):
        if len(self.artworks) == 0:
            print("Gallery is empty.")
        else:
            print("\nArtworks in Gallery:")
            for art in self.artworks:
                print("-", art)

    def __del__(self):
        print("Art Gallery closed. All data cleared.")


gallery = ArtGallery()

while True:
    print("\n--- Art Gallery Menu ---")
    print("1. Add Artwork")
    print("2. Remove Artwork")
    print("3. Display Artworks")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        art = input("Enter artwork name: ")
        gallery.add_artwork(art)

    elif choice == "2":
        art = input("Enter artwork name to remove: ")
        gallery.remove_artwork(art)

    elif choice == "3":
        gallery.display_artworks()

    elif choice == "4":
        print("Exiting program...")
        del gallery
        break

    else:
        print("Invalid choice! Try again.")