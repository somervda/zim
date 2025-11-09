# Notes
# See https://wiki.openzim.org/wiki/ZIM_file_format 
# Namespace	Description
# C	User content entries - see Article Format
# M	ZIM metadata - see Metadata
# W	Well know entries (MainPage, Favicon) - see Well known entries
# X	search indexes - see Search indexes




from zimply import ZIMFile
zim = ZIMFile("wikipedia_en_100_mini_2025-10.zim",encoding="utf-8")
print("Article Count:",zim.__len__())

articles = iter(zim)
for url, title, idx in articles:  # retrieve articles one by one
    print(title)
# for idx in range(zim.__len__()):
#     # get the Directory Entry
#     entry = zim.read_directory_entry_by_index(idx)
#     print(idx,entry['namespace'],entry['url']," Title:",entry['title'])
#     if entry['namespace'] == "A":
#         print(entry['url'])
