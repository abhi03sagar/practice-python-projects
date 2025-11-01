import json

file_name = "youtube_videos.txt"

def load_data():
    try:
        with open(file_name, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    
def save_video_data(video_data):
    with open(file_name, "w") as file:
        json.dump(video_data, file)
    
def add_video(video_data):   
    video_name = input("Add a new video name: ")
    video_duration = input("Add video duration: ")
    video_data.append({"name": video_name, "duration": video_duration})
    save_video_data(video_data)

def view_video(video_data):
    for index, video in enumerate(video_data, start=1):
        print(f"{index}. {video['name']}: {video['duration']}")
def delete_video(video_data):
    view_video(video_data)
    video_index = int(input("Enter the video number to delete: "))
    if 1 <= video_index <= len(video_data):
        del video_data[video_index - 1]
        save_video_data(video_data)
    else:
        print("Invalid video number.")

def update_video(video_data):
    view_video(video_data)
    video_index = int(input("Enter the video number to update: "))
    if 1 <= video_index <= len(video_data):
        video_name = input("Enter the new video name: ")
        video_duration = input("Enter the new video duration: ")
        video_data[video_index - 1] = {"name": video_name, "duration": video_duration}
        save_video_data(video_data)
    else:
        print("Invalid video number.")

def main():
    while True:
        print("\n Youtube Manager | Choose an option:")
        print("1. Add Video")
        print("2. Delete Video")
        print("3. Update Video")
        print("4. View Videos")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")
        match choice:
            case "1":
                add_video(video_data)
            case "2":
                delete_video(video_data)
            case "3":
                update_video(video_data)
            case "4":
                view_video(video_data)
            case "5":
                print("Exiting Youtube Manager. Goodbye!")
                break
            case _:
                print("Invalid choice. Please enter a number between 1 and 5.")
if __name__ == "__main__":
    video_data = load_data()
    main()