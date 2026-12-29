# 能看，会卡，试试scrapy

import re
import binascii

import requests

headers_m3u8 = {
    'accept': '*/*',
    'accept-language': 'zh-CN,zh;q=0.9',
    'origin': 'https://www.luffycity.com',
    'priority': 'u=1, i',
    'referer': 'https://www.luffycity.com/',
    'sec-ch-ua': '"Chromium";v="130", "Google Chrome";v="130", "Not?A_Brand";v="99"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'cross-site',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36',
}

params_m3u8 = {
    'pid': '1750322677509X1288160',
    'device': 'desktop',
}

response_m3u8 = requests.get(
    'https://hls.videocc.net/d1977c4d68/9/d1977c4d685b5ce47445d4668b5d0369_1.m3u8',
    params=params_m3u8,
    headers=headers_m3u8,
)

# print(response_m3u8.text)

key_url = re.findall('URI="(.*?)"', response_m3u8.text)[0]
iv = re.findall('IV=(.*?)\n', response_m3u8.text)[0]
ts_url = re.findall('\n(.*?)\n', response_m3u8.text)
print(key_url)
print(iv)
# print(ts_url)
ts_url.pop(0)
ts_url.pop(0)
ts_url.pop(0)

# 请求keyurl  请求信息去网站复制
# 该请求具有实时性，一段时间后会过期，届时需要重新获取headers和params
import requests

headers = {
    'accept': '*/*',
    'accept-language': 'zh-CN,zh;q=0.9',
    'origin': 'https://www.luffycity.com',
    'priority': 'u=1, i',
    'referer': 'https://www.luffycity.com/',
    'sec-ch-ua': '"Chromium";v="130", "Google Chrome";v="130", "Not?A_Brand";v="99"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'cross-site',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36',
}

params = {
    'token': '3a84ee7d-fbdf-4a3a-8691-7bee6e8a286f-7757679p2c325848499lkkp0pmm0lkl2m',
}

response = requests.get(
    url=key_url,
    params=params,
    headers=headers,
)


print(response.content)

from Crypto.Cipher import AES

iv_ = binascii.unhexlify(iv[2:])  # 十六进制转2进制

print(iv_)
aes = AES.new(response.content, AES.MODE_CBC, iv_)  # 解密方法
print(aes)

# 法1
with open('luffy.ts', 'ab') as f:
    for ts in ts_url:
        ts_content = requests.get(ts, headers=headers).content
        f.write(aes.decrypt(ts_content))  # 解密视频数据
# 法2
# n = 1
# ts_files = []
# for ts in ts_url:
#     ts_files.append(f'luffy{n}.ts')
#     ts_content = requests.get(ts, headers=headers).content
#     with open(f'luffy{n}' + '.ts', 'wb') as f:
#         f.write(aes.decrypt(ts_content))  # 解密视频数据
#     n += 1
#
# from moviepy.editor import VideoFileClip, concatenate_videoclips
#
# # 定义要合并的TS视频片段列表
#
# video_clips = [VideoFileClip(file) for file in ts_files]
# final_clip = concatenate_videoclips(video_clips)
# # final_clip.write_videofile("output3.mp4", codec="libx264")  # codec 转mp4时编解码
#
# final_clip.to_videofile('merged_output.mp4', fps=24, remove_temp=False, codec='libx264')
# # fps帧率  remove_temp参数设置为False以保留合并时创建的临时文件

