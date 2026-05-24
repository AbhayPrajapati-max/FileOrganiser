import os
import shutil

download_folder=r'C:\Users\91930\Downloads'

fileTypes={
    '.mp3':'Music',
    '.mp4':'Video'
}
for file in os.listdir(download_folder):
    location=os.path.join(download_folder,file)
    if os.path.isfile(location):
        extention=os.path.splitext(file)[1]
        #print(extention)
        if extention in fileTypes:
           foldername=fileTypes[extention]
           newLocation=os.path.join(download_folder,foldername)
           os.makedirs(newLocation,exist_ok=True)
           shutil.move(location,newLocation)
           print(f'this {file} moved ')
print('-------Success------')           
           