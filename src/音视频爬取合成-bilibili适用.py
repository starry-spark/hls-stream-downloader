'''
bilibili适用
xhr类型
Content-Type: vedio/mp4
'''

# 视频
import requests
url1 = 'https://upos-sz-mirror08c.bilivideo.com/upgcxcode/13/42/28504624213/28504624213-1-100022.m4s?e=ig8euxZM2rNcNbdlhoNvNC8BqJIzNbfqXBvEqxTEto8BTrNvN0GvT90W5JZMkX_YN0MvXg8gNEV4NC8xNEV4N03eN0B5tZlqNxTEto8BTrNvNeZVuJ10Kj_g2UB02J0mN0B5tZlqNCNEto8BTrNvNC7MTX502C8f2jmMQJ6mqF2fka1mqx6gqj0eN0B599M=&trid=dcb67208577549d280ba3ae1ccfcd7cu&mid=0&deadline=1749369223&tag=&nbs=1&uipk=5&oi=0x240884390120152b484dabcfd00ee07f&platform=pc&gen=playurlv3&os=08cbv&og=hw&upsig=2f1155f287496523537e9c8b50c3fb41&uparams=e,trid,mid,deadline,tag,nbs,uipk,oi,platform,gen,os,og&bvc=vod&nettype=0&bw=194933&f=u_0_0&agrr=0&buvid=94E8DADC-60B2-6765-10BA-CD3ED37D6B9B58137infoc&build=0&dl=0&orderid=0,3'
headers1 = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Safari/537.36 Edg/127.0.0.0',
    'referer': 'https://www.bilibili.com/video/BV1KsAfekEMC/?vd_source=fe9fb59a7ea2a3861df493ae44aa4b18'
}

res = requests.get(url1, headers=headers1)
print(res.status_code)
open("bilibili.mp4", "wb").write(res.content)


#
# 音频
url2 = 'https://upos-sz-mirror08c.bilivideo.com/upgcxcode/13/42/28504624213/28504624213-1-30216.m4s?e=ig8euxZM2rNcNbdlhoNvNC8BqJIzNbfqXBvEqxTEto8BTrNvN0GvT90W5JZMkX_YN0MvXg8gNEV4NC8xNEV4N03eN0B5tZlqNxTEto8BTrNvNeZVuJ10Kj_g2UB02J0mN0B5tZlqNCNEto8BTrNvNC7MTX502C8f2jmMQJ6mqF2fka1mqx6gqj0eN0B599M=&platform=pc&mid=0&tag=&nbs=1&uipk=5&gen=playurlv3&os=08cbv&oi=0x240884390120152b484dabcfd00ee07f&og=hw&deadline=1749369223&trid=dcb67208577549d280ba3ae1ccfcd7cu&upsig=77d4ac810ca3e7757f12d5845f5952f1&uparams=e,platform,mid,tag,nbs,uipk,gen,os,oi,og,deadline,trid&bvc=vod&nettype=0&bw=52301&buvid=94E8DADC-60B2-6765-10BA-CD3ED37D6B9B58137infoc&build=0&dl=0&f=u_0_0&agrr=0&orderid=0,3'

headers2 = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Safari/537.36 Edg/127.0.0.0',
    'referer': 'https://www.bilibili.com/video/BV1KsAfekEMC/?vd_source=fe9fb59a7ea2a3861df493ae44aa4b18'

}
res = requests.get(url2, headers=headers2)
print(res.status_code)
open("bilibili.mp3", "wb").write(res.content)

from moviepy.editor import*
# 素材导入
Video_data = VideoFileClip('bilibili.mp4')
Audio_data = AudioFileClip('bilibili.mp3')
# 剪辑工作
final_data = Video_data.set_audio(Audio_data)
# 导出文件
final_data.write_videofile('画师JW.mp4')
