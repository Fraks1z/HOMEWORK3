import os

class NotesManager:
    def __init__(self):
        self.notes_dir = 'notes'
        if not os.path.exists(self.notes_dir):
            os.mkdir(self.notes_dir)

    def add_note(self, title: str, text: str) -> str:
        filename = f"{title}.txt"
        file_path = os.path.join(self.notes_dir, filename)
        try:
            with open(file_path, "w") as file:
                file.write(text)
            return file_path
        except Exception as e:
            print(f"Error {e}")
            return ''

    def list_notes(self):
        if not os.path.exists(self.notes_dir):

            print("Please, create new folder")
            return []
        files = os.listdir(self.notes_dir)
        if files:
            print("List of files: ")
            for f in files:
                name, ext = os.path.splitext(f)
                print(f"{name}")

        else:
            print("Your folder is empty")
        return files

    def read_note(self, title: str) -> str:
        filename = f"{title}.txt"
        file_path = os.path.join(self.notes_dir, filename)
        if not os.path.exists(file_path):
            print(f"Your note was not found")
            return
        try:
            with open(file_path, 'r') as f:
                content = f.read()
            print(f"{title}")
            print(content if content else "(empty)")
        except Exception as e:
            print(f"Error {e}")

    def delete_note(self, title: str) -> str:
        filename = f"{title}.txt"
        file_path = os.path.join(self.notes_dir, filename)
        if not os.path.exists(file_path):
            print('Your note was not found')
            return
        try:
            os.remove(file_path)
            print('Your note was deleted')
        except Exception as e:
            print(f"Error {e}")

    def clear_notes(self):
        if not os.path.exists(self.notes_dir):
            print('Your folder does not exist')
            return
        files = os.listdir(self.notes_dir)
        if not files:
            print('your folder is already empty')
            return
        deleted = 0
        for f in files:
            file_path = os.path.join(self.notes_dir, f)
            try:
                if os.path.isfile(file_path):
                    os.remove(file_path)
                    deleted += 1
            except Exception as e:
                print("Couldn't delete")
            print(f"Folder deleted {deleted}")


def main():
    manager = NotesManager()
    while True:
        print("1) Creating the note")
        print("2) Output list of files")
        print("3) Output content of file")
        print("4) Delete file")
        print("5) Clear file")
        print("6) Exit")
        choice = input("Choose action: ").strip()

        if choice == '1':
            title = input("Enter name for note: ").strip()
            if not title:
                print('Inappropriate name')
                continue
            print("To complete the work, enter an empty line")
            lines = []
            while True:
                line = input()
                if line == '':
                    break
                lines.append(line)
            text = "\n".join(lines)
            manager.add_note(title, text)

        elif choice == '2':
            manager.list_notes()

        elif choice == '3':
            title = input('Enter note name: ').strip()
            if title:
                manager.read_note(title)
            else:
                print('Inappropriate name')

        elif choice == '4':
            title = input("Enter note name ").strip()
            if title:
                manager.delete_note(title)
            else:
                print('Inappropriate name')

        elif choice == '5':
            manager.clear_notes()
            print("All notes have been deleted")

        elif choice == '6':
            print("Exit")
            break

        else:
            print('Incorrect input. Please select a number from 1 to 6.')


if __name__ == "__main__":
    main()