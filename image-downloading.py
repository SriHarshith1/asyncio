import asyncio
import time
import requests
from PIL import Image

import aiohttp        
import aiofiles

IMAGE_URLS = [
    "https://images.unsplash.com/photo-1516117172878-fd2c41f4a759?w=1920&h=1080&fit=crop",
    "https://images.unsplash.com/photo-1532009324734-20a7a5813719?w=1920&h=1080&fit=crop",
    "https://images.unsplash.com/photo-1524429656589-6633a470097c?w=1920&h=1080&fit=crop",
    "https://images.unsplash.com/photo-1530224264768-7ff8c1789d79?w=1920&h=1080&fit=crop",
    "https://images.unsplash.com/photo-1564135624576-c5c88640f235?w=1920&h=1080&fit=crop",
    "https://images.unsplash.com/photo-1541698444083-023c97d3f4b6?w=1920&h=1080&fit=crop",
    "https://images.unsplash.com/photo-1522364723953-452d3431c267?w=1920&h=1080&fit=crop",
    "https://images.unsplash.com/photo-1493976040374-85c8e12f0c0e?w=1920&h=1080&fit=crop",
    "https://images.unsplash.com/photo-1530122037265-a5f1f91d3b99?w=1920&h=1080&fit=crop",
    "https://images.unsplash.com/photo-1516972810927-80185027ca84?w=1920&h=1080&fit=crop",
    "https://images.unsplash.com/photo-1550439062-609e1531270e?w=1920&h=1080&fit=crop",
    "https://images.unsplash.com/photo-1549692520-acc6669e2f0c?w=1920&h=1080&fit=crop",
]

def download_images(image_urls):
    for i in range(len(IMAGE_URLS)):
        image_name = f"image{i}.jpg"
        url = image_urls[i]
        r = requests.get(url, stream=True)
        with open(image_name, 'wb') as f:
            for chunk in r.iter_content():
                f.write(chunk)

t1 = time.perf_counter()
download_images(image_urls = IMAGE_URLS)
t2 = time.perf_counter()

print(f"time taken to download synchronously : {t2 - t1}")


async def async_download(url, filename):
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as resp:
            if resp.status == 200:
                async with aiofiles.open(filename, mode='wb') as f:
                    await f.write(await resp.read())

async def main(image_urls):
    tasks = []
    for i, url in enumerate(image_urls, start=1):
        task = asyncio.create_task(async_download(url, f"async-image{i}.jpg"))
        tasks.append(task)
    
    await asyncio.gather(*tasks)

t1 = time.perf_counter()
asyncio.run(main(IMAGE_URLS))
t2 = time.perf_counter()

print(f"time taken to download asynchronously : {t2 - t1}")

# downloading images with asynchronous program takes a lot less time 
