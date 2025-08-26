from school_sdk import Examppm

homepage = Examppm("juhairfahmid@gmail.com", "1234")
homepage_data = homepage.get_homepage_info()
print(homepage_data["data"])

# for item in homepage_data["data"]:
#     for data in item:
#         print(data)

# announcements_count = 0
# events_count = 0
# gallery_count = 0





















# for i in homepage_data["data"]["announcements"]:
#     announcements_count += 1

# for i in homepage_data["data"]["events"]:
#     events_count += 1

# for i in homepage_data["data"]["gallery"]:
#     gallery_count += 1

# print(f"Total Announcement = {announcements_count} , Total Event = {events_count} , Total Gallery = {gallery_count}")
 
