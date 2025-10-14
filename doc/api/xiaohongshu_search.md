# Xiaohongshu_Search (Xiaohongshu Notes Search V3)

## OpenAPI Specification

```yaml
openapi: 3.0.1
info:
  title: ''
  description: ''
  version: 1.0.0
paths:
  /tools/xiaohongshu/app/search_notes:
    get:
      summary: Xiaohongshu_Search (Xiaohongshu Notes Search V3)
      deprecated: false
      description: '**Price: 0.02PTC/time**'
      tags:
        - Default module/Information Processing/302.AI/Information search
      parameters:
        - name: keyword
          in: query
          description: Keywords
          required: true
          example: ai
          schema:
            type: string
        - name: sort_type
          in: query
          description: >-
            general/popularity_descending/time_descending/comment_descending/collect_descending
          required: false
          example: general
          schema:
            type: string
        - name: page
          in: query
          description: Page number
          required: false
          example: '1'
          schema:
            type: string
        - name: filter_note_type
          in: query
          description: Unlimited / Video Note / Regular Note
          required: false
          example: 不限
          schema:
            type: string
        - name: filter_note_time
          in: query
          description: Unlimited / Within one day / Within one week / Within half a year
          required: false
          example: 不限
          schema:
            type: string
        - name: search_id
          in: query
          description: >-
            Search ID. It can be omitted in the first request; the server will
            generate a searchId. When paginating, you need to include the
            searchId returned by the server.
          required: false
          schema:
            type: string
        - name: session_id
          in: query
          description: >-
            Session ID. It is optional for the first request; the server will
            generate a sessionId. When paginating, include the sessionId
            returned by the server.
          required: false
          schema:
            type: string
        - name: Authorization
          in: header
          description: ''
          required: false
          example: Bearer {{YOUR_API_KEY}}
          schema:
            type: string
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                type: object
                properties: {}
                x-apifox-orders: []
          headers: {}
          x-apifox-name: 成功
      security: []
      x-apifox-folder: Default module/Information Processing/302.AI/Information search
      x-apifox-status: released
      x-run-in-apifox: https://app.apifox.com/web/project/5037766/apis/api-341489260-run
components:
  schemas: {}
  securitySchemes: {}
servers:
  - url: https://api.302.ai
    description: Production Environment
security: []

```
import http.client

conn = http.client.HTTPSConnection("api.302.ai")
payload = ''
headers = {

}
conn.request("GET", "/tools/xiaohongshu/app/search_notes?keyword=ai", payload, headers)
res = conn.getresponse()
data = res.read()
print(data.decode("utf-8"))

{
    "cache_message": "This request will be cached. You can access the cached result directly using the URL below, valid for 24 hours.",
    "cache_message_zh": "本次请求将被缓存，你可以使用下面的 URL 直接访问缓存结果，有效期为 24 小时。",
    "cache_url": "https://cache.tikhub.io/api/v1/cache/public/6181915e-d8b6-4a5f-a59f-9ff3524fdb8e?sign=ca7508d6b4e769397880bc4fc64ffd26918def2d324e9345223b84098b5cc254",
    "code": 200,
    "data": {
        "code": 0,
        "data": {
            "can_cut": false,
            "cur_cut_number": 0,
            "dqa_authorized_user_by_shared": false,
            "is_broad_query": true,
            "items": [
                {
                    "model_type": "note",
                    "note": {
                        "advanced_widgets_groups": {
                            "groups": [
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "note_next_step",
                                        "second_jump_bar",
                                        "note_collection",
                                        "cooperate_binds",
                                        "rec_next_infos",
                                        "video_marks",
                                        "product_review",
                                        "related_search",
                                        "video_goods_cards",
                                        "cooperate_comment_component",
                                        "ads_goods_cards",
                                        "ads_comment_component",
                                        "goods_card_v2",
                                        "video_recommend_tag",
                                        "buyable_goods_card_v2",
                                        "cooperate_search_component",
                                        "ads_engage_bar",
                                        "challenge_card",
                                        "cooperate_engage_bar",
                                        "pgy_comment_component",
                                        "pgy_engage_bar",
                                        "related_recommend",
                                        "next_note_guide",
                                        "widgets_ndb",
                                        "pgy_bbc_exp",
                                        "brand_max_trailer",
                                        "super_activity",
                                        "note_nice_guide",
                                        "pin_search_highlights",
                                        "widgets_enhance",
                                        "packed_goods",
                                        "packed_buyable_goods",
                                        "widgets_ncb",
                                        "note_nice_compound",
                                        "live_shooting_flag",
                                        "widgets_nbb",
                                        "poi_declare",
                                        "async_group"
                                    ],
                                    "mode": 1
                                },
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "vote_stickers",
                                        "bullet_comment_lead",
                                        "note_search_box",
                                        "interact_pk",
                                        "interact_vote",
                                        "guide_heuristic",
                                        "guide_post",
                                        "video_foot_bar",
                                        "follow_guide",
                                        "share_to_msg",
                                        "note_share_prompt_v1",
                                        "note_share_prompt_v2",
                                        "group_share",
                                        "share_guide_bubble",
                                        "goods_enhance_component",
                                        "guide_navigator",
                                        "sync_group"
                                    ],
                                    "mode": 0
                                }
                            ]
                        },
                        "collected": false,
                        "collected_count": 79,
                        "comments_count": 0,
                        "corner_tag_info": [
                            {
                                "icon": "",
                                "location": -1,
                                "style": 0,
                                "text": "RAVbWO97P2MJo6KN1QfC4aWko8oQS5U6YhM0aBOgLPMcIzmmmKUqL2rShwNz3Mq6Jn2mLS+3UQ9MUyilLXb2P4BzRlrTbqH6K0",
                                "text_en": "",
                                "type": "ubt_sig_token"
                            },
                            {
                                "icon": "http://picasso-static.xiaohongshu.com/fe-platform/e9b67af62f67d9d6cfac936f96ad10a85fdb868e.png",
                                "location": 5,
                                "style": 0,
                                "text": "2天前",
                                "text_en": "2 days ago",
                                "type": "publish_time"
                            }
                        ],
                        "cover_image_index": 0,
                        "debug_info_str": "",
                        "desc": "推出“Cursor Learn”首门课程：由六个视频构成的AI基础入门系列，面向初学者。内容涵盖tokens、上下文与智",
                        "extract_text_enabled": 0,
                        "geo_info": {
                            "distance": ""
                        },
                        "has_music": false,
                        "id": "68d8695b000000000e02794f",
                        "images_list": [
                            {
                                "fileid": "spectrum/1040g34o31mv135mt4u105nic17kg89vaofjjjog",
                                "height": 1080,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "spectrum/1040g34o31mv135mt4u105nic17kg89vaofjjjog",
                                "url": "http://sns-na-i1.xhscdn.com/spectrum/1040g34o31mv135mt4u105nic17kg89vaofjjjog?imageView2/2/w/576/format/webp/q/88|imageMogr2/strip&redImage/frame/0&ap=5&sc=SRH_PRV&sign=2313ac141444f199a44b4811294faec1&t=68db54f9",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/spectrum/1040g34o31mv135mt4u105nic17kg89vaofjjjog?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=2313ac141444f199a44b4811294faec1&t=68db54f9",
                                "width": 1920
                            }
                        ],
                        "interaction_area": {
                            "status": false,
                            "text": "56",
                            "type": 1
                        },
                        "last_update_time": 0,
                        "liked": false,
                        "liked_count": 56,
                        "nice_count": 0,
                        "niced": false,
                        "note_attributes": [],
                        "result_from": "",
                        "shared_count": 19,
                        "tag_info": {
                            "title": "",
                            "type": ""
                        },
                        "timestamp": 1759013211,
                        "title": "Cursor 1小时AI入门课",
                        "type": "video",
                        "update_time": 1759013278000,
                        "user": {
                            "followed": false,
                            "images": "https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31ms9tc9l4u005nic17kg89vair8g6og?imageView2/2/w/80/format/jpg",
                            "nickname": "AI科技观察员",
                            "red_id": "790488722",
                            "red_official_verified": false,
                            "red_official_verify_type": 0,
                            "show_red_official_verify_icon": false,
                            "track_duration": 0,
                            "userid": "5e4c09e900000000010027ea"
                        },
                        "video_info_v2": {
                            "capa": {
                                "duration": 242,
                                "frame_ts": 0,
                                "is_upload": false,
                                "is_user_select": false
                            },
                            "consumer": {
                                "can_super_resolution": false
                            },
                            "image": {
                                "thumbnail": "http://sns-na-i1.xhscdn.com/frame/110/0/01e8d869562b02f4001000000001998d5ba279_0.webp?imageView2/2/w/5000/h/5000/format/webp/q/90&ap=5&sc=SRH_ORG&sign=a7c1e4844beff0400c5b2e993596f17a&t=68db54f9",
                                "thumbnail_dim": "http://sns-na-i1.xhscdn.com/frame/110/0/01e8d869562b02f4001000000001998d5ba279_0.webp?imageView2/2/w/720/h/720/format/webp&ap=5&sc=SRH_SPRT&sign=a7c1e4844beff0400c5b2e993596f17a&t=68db54f9"
                            },
                            "media": {
                                "stream": {
                                    "av1": [],
                                    "h264": [
                                        {
                                            "audio_bitrate": 56024,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 242581,
                                            "avg_bitrate": 835567,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/1/110/258/01e8d869562b02f401037001998d5c736d_258.mp4"
                                            ],
                                            "default_stream": 0,
                                            "duration": 242582,
                                            "format": "mp4",
                                            "fps": 23,
                                            "hdr_type": 0,
                                            "height": 720,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/1/110/258/01e8d869562b02f401037001998d5c736d_258.mp4?sign=9d9e43fbaa4a938ec46d814d9d39270c&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "0"
                                            },
                                            "psnr": 0,
                                            "quality_type": "HD",
                                            "rotate": 0,
                                            "size": 25336690,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "X264_MP4",
                                            "stream_type": 258,
                                            "video_bitrate": 774214,
                                            "video_codec": "h264",
                                            "video_duration": 242533,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 59,
                                            "width": 1280
                                        }
                                    ],
                                    "h265": [
                                        {
                                            "audio_bitrate": 128056,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 242581,
                                            "avg_bitrate": 461013,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/1/110/114/01e8d869562b02f401037001998d5dbdf4_114.mp4"
                                            ],
                                            "default_stream": 1,
                                            "duration": 242582,
                                            "format": "mp4",
                                            "fps": 23,
                                            "hdr_type": 0,
                                            "height": 720,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/1/110/114/01e8d869562b02f401037001998d5dbdf4_114.mp4?sign=52f05a67e593181e0231509bb6479d94&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "1"
                                            },
                                            "psnr": 44.994998931884766,
                                            "quality_type": "HD",
                                            "rotate": 0,
                                            "size": 13979188,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "R265_MP4_720P_114_android",
                                            "stream_type": 114,
                                            "video_bitrate": 327546,
                                            "video_codec": "hevc",
                                            "video_duration": 242533,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 62,
                                            "width": 1280
                                        },
                                        {
                                            "audio_bitrate": 128056,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 242581,
                                            "avg_bitrate": 647963,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/1/110/115/01e8d869562b02f401037001998d5f2811_115.mp4"
                                            ],
                                            "default_stream": 0,
                                            "duration": 242582,
                                            "format": "mp4",
                                            "fps": 23,
                                            "hdr_type": 0,
                                            "height": 1080,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/1/110/115/01e8d869562b02f401037001998d5f2811_115.mp4?sign=03f2864f533aa49515dc92d02d29258d&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "1"
                                            },
                                            "psnr": 46.244998931884766,
                                            "quality_type": "FHD",
                                            "rotate": 0,
                                            "size": 19648029,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "R265_MP4_1080P_115_and",
                                            "stream_type": 115,
                                            "video_bitrate": 514532,
                                            "video_codec": "hevc",
                                            "video_duration": 242533,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 73,
                                            "width": 1920
                                        }
                                    ],
                                    "h266": []
                                },
                                "user_level": 0,
                                "video": {
                                    "biz_id": "281712923724380495",
                                    "biz_name": 110,
                                    "bound": [
                                        {
                                            "h": 0,
                                            "w": 0,
                                            "x": 0,
                                            "y": 0
                                        }
                                    ],
                                    "drm_type": 0,
                                    "duration": 243,
                                    "hdr_type": 0,
                                    "height": 1080,
                                    "md5": "1a96131db964f840b7a60db99203b5a7",
                                    "opaque1": {
                                        "audioClsInfo": "{\"music_ratio\":0.08897413649723987,\"freesound_ratio\":0.03254547691067328,\"speech_ratio\":0.9156457496364073}",
                                        "audioLevInfo": "{\"audio_quality_level\":\"G+\",\"mos_overall\":3.6115,\"version\":\"3.0\"}",
                                        "bottomAvgLuma": "141",
                                        "domestic": "1",
                                        "hasHumanVoice": "true",
                                        "insertSubtitleLanguages": "[\"en-US\"]",
                                        "isSupportSubtitle": "true",
                                        "loudnorm": "{\"lra\":7.4,\"htp\":-6.68,\"hldn\":-27.81,\"ldn\":-27.9,\"thr\":-38.48}",
                                        "rightAvgLuma": "75",
                                        "topAvgLuma": "138",
                                        "videoLanguage": "[\"en-US\"]"
                                    },
                                    "stream_types": [
                                        258,
                                        114,
                                        115
                                    ],
                                    "width": 1920
                                },
                                "video_id": 137597735563625200
                            }
                        },
                        "widgets_context": "{\"video\":true,\"origin_video_key\":\"spectrum/1040g0jg31mv1363e4q005nic17kg89va5ujq25g\",\"flags\":{\"sound_track\":true},\"author_id\":\"5e4c09e900000000010027ea\",\"author_name\":\"AI科技观察员\",\"video_duration\":242}"
                    }
                },
                {
                    "model_type": "note",
                    "note": {
                        "advanced_widgets_groups": {
                            "groups": [
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "note_next_step",
                                        "second_jump_bar",
                                        "note_collection",
                                        "cooperate_binds",
                                        "rec_next_infos",
                                        "video_marks",
                                        "product_review",
                                        "related_search",
                                        "video_goods_cards",
                                        "cooperate_comment_component",
                                        "ads_goods_cards",
                                        "ads_comment_component",
                                        "goods_card_v2",
                                        "video_recommend_tag",
                                        "buyable_goods_card_v2",
                                        "cooperate_search_component",
                                        "ads_engage_bar",
                                        "challenge_card",
                                        "cooperate_engage_bar",
                                        "pgy_comment_component",
                                        "pgy_engage_bar",
                                        "related_recommend",
                                        "next_note_guide",
                                        "widgets_ndb",
                                        "pgy_bbc_exp",
                                        "brand_max_trailer",
                                        "super_activity",
                                        "note_nice_guide",
                                        "pin_search_highlights",
                                        "widgets_enhance",
                                        "packed_goods",
                                        "packed_buyable_goods",
                                        "widgets_ncb",
                                        "note_nice_compound",
                                        "live_shooting_flag",
                                        "widgets_nbb",
                                        "poi_declare",
                                        "async_group"
                                    ],
                                    "mode": 1
                                },
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "vote_stickers",
                                        "bullet_comment_lead",
                                        "note_search_box",
                                        "interact_pk",
                                        "interact_vote",
                                        "guide_heuristic",
                                        "guide_post",
                                        "video_foot_bar",
                                        "follow_guide",
                                        "share_to_msg",
                                        "note_share_prompt_v1",
                                        "note_share_prompt_v2",
                                        "group_share",
                                        "share_guide_bubble",
                                        "goods_enhance_component",
                                        "guide_navigator",
                                        "sync_group"
                                    ],
                                    "mode": 0
                                }
                            ]
                        },
                        "collected": false,
                        "collected_count": 346,
                        "comments_count": 0,
                        "corner_tag_info": [
                            {
                                "icon": "",
                                "location": -1,
                                "style": 0,
                                "text": "RAcJnoqfT5duR8QWuy92Au1ECl/QwutnFqXkDbwAdIej7dVa3mUx5Nqch5g7K3bT+VeEzES3Vq2paHtXARNdFIT4XqLlRxKDSe",
                                "text_en": "",
                                "type": "ubt_sig_token"
                            },
                            {
                                "icon": "http://picasso-static.xiaohongshu.com/fe-platform/e9b67af62f67d9d6cfac936f96ad10a85fdb868e.png",
                                "location": 5,
                                "style": 0,
                                "text": "5天前",
                                "text_en": "5 days ago",
                                "type": "publish_time"
                            }
                        ],
                        "cover_image_index": 0,
                        "debug_info_str": "",
                        "desc": "DeepCrawler 是 hyperbrowser 提供的开源工具。它可自动扫描并发现任意网站的所有 API 端点。适",
                        "extract_text_enabled": 0,
                        "geo_info": {
                            "distance": ""
                        },
                        "has_music": false,
                        "id": "68d396bf000000000b03e38d",
                        "images_list": [
                            {
                                "fileid": "spectrum/1040g34o31mqacg36l2105nic17kg89vajumg078",
                                "height": 720,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "spectrum/1040g34o31mqacg36l2105nic17kg89vajumg078",
                                "url": "http://sns-na-i1.xhscdn.com/spectrum/1040g34o31mqacg36l2105nic17kg89vajumg078?imageView2/2/w/576/format/webp/q/88|imageMogr2/strip&redImage/frame/0&ap=5&sc=SRH_PRV&sign=8a879e96ddab5bb0914787990d591585&t=68db54f9",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/spectrum/1040g34o31mqacg36l2105nic17kg89vajumg078?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=8a879e96ddab5bb0914787990d591585&t=68db54f9",
                                "width": 920
                            }
                        ],
                        "interaction_area": {
                            "status": false,
                            "text": "187",
                            "type": 1
                        },
                        "last_update_time": 0,
                        "liked": false,
                        "liked_count": 187,
                        "nice_count": 0,
                        "niced": false,
                        "note_attributes": [],
                        "result_from": "",
                        "shared_count": 38,
                        "tag_info": {
                            "title": "",
                            "type": ""
                        },
                        "timestamp": 1758697151,
                        "title": "开源网站API端点自动发现",
                        "type": "video",
                        "update_time": 1758698394000,
                        "user": {
                            "followed": false,
                            "images": "https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31ms9tc9l4u005nic17kg89vair8g6og?imageView2/2/w/80/format/jpg",
                            "nickname": "AI科技观察员",
                            "red_id": "790488722",
                            "red_official_verified": false,
                            "red_official_verify_type": 0,
                            "show_red_official_verify_icon": false,
                            "track_duration": 0,
                            "userid": "5e4c09e900000000010027ea"
                        },
                        "video_info_v2": {
                            "capa": {
                                "duration": 19,
                                "frame_ts": 0,
                                "is_upload": false,
                                "is_user_select": false
                            },
                            "consumer": {
                                "can_super_resolution": false
                            },
                            "image": {
                                "thumbnail": "http://sns-na-i1.xhscdn.com/frame/110/0/01e8d396b314171e001000000001997a84ec3d_0.webp?imageView2/2/w/5000/h/5000/format/webp/q/90&ap=5&sc=SRH_ORG&sign=1004b0e542058705cfa167232dbb948e&t=68db54f9",
                                "thumbnail_dim": "http://sns-na-i1.xhscdn.com/frame/110/0/01e8d396b314171e001000000001997a84ec3d_0.webp?imageView2/2/w/720/h/720/format/webp&ap=5&sc=SRH_SPRT&sign=1004b0e542058705cfa167232dbb948e&t=68db54f9"
                            },
                            "media": {
                                "stream": {
                                    "av1": [],
                                    "h264": [
                                        {
                                            "audio_bitrate": 0,
                                            "audio_channels": 0,
                                            "audio_duration": 0,
                                            "avg_bitrate": 688736,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/79/110/258/01e8d396b314171e4f037001997a84f309_258.mp4"
                                            ],
                                            "default_stream": 0,
                                            "duration": 19800,
                                            "format": "mp4",
                                            "fps": 30,
                                            "hdr_type": 0,
                                            "height": 720,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/79/110/258/01e8d396b314171e4f037001997a84f309_258.mp4?sign=9f54bf12ae0a3c81687cf53ebfabab41&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "0"
                                            },
                                            "psnr": 0,
                                            "quality_type": "HD",
                                            "rotate": 0,
                                            "size": 1704622,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "X264_MP4",
                                            "stream_type": 258,
                                            "video_bitrate": 685633,
                                            "video_codec": "h264",
                                            "video_duration": 19800,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 59,
                                            "width": 920
                                        }
                                    ],
                                    "h265": [
                                        {
                                            "audio_bitrate": 0,
                                            "audio_channels": 0,
                                            "audio_duration": 0,
                                            "avg_bitrate": 340834,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/1/110/178/01e8d396b314171e01037001997e4d3a56_178.mp4"
                                            ],
                                            "default_stream": 1,
                                            "duration": 19767,
                                            "format": "mp4",
                                            "fps": 60,
                                            "hdr_type": 0,
                                            "height": 720,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/1/110/178/01e8d396b314171e01037001997e4d3a56_178.mp4?sign=5f9e277509b45ec8db74f854c913a8e1&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "1"
                                            },
                                            "psnr": 43.4119987487793,
                                            "quality_type": "HD",
                                            "rotate": 0,
                                            "size": 842159,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "R265_MP4_720P_178_ANDROID",
                                            "stream_type": 178,
                                            "video_bitrate": 334644,
                                            "video_codec": "hevc",
                                            "video_duration": 19766,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 62,
                                            "width": 920
                                        },
                                        {
                                            "audio_bitrate": 0,
                                            "audio_channels": 0,
                                            "audio_duration": 0,
                                            "avg_bitrate": 572838,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/1/110/179/01e8d396b314171e01037001997e4d0ae8_179.mp4"
                                            ],
                                            "default_stream": 0,
                                            "duration": 19767,
                                            "format": "mp4",
                                            "fps": 60,
                                            "hdr_type": 0,
                                            "height": 1080,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/1/110/179/01e8d396b314171e01037001997e4d0ae8_179.mp4?sign=43d217c0ec28f969f36f8cecf6d7e38d&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "1"
                                            },
                                            "psnr": 43.59600067138672,
                                            "quality_type": "FHD",
                                            "rotate": 0,
                                            "size": 1415413,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "R265_MP4_1080P_179_android_mid",
                                            "stream_type": 179,
                                            "video_bitrate": 566644,
                                            "video_codec": "hevc",
                                            "video_duration": 19766,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 73,
                                            "width": 1380
                                        },
                                        {
                                            "audio_bitrate": 0,
                                            "audio_channels": 0,
                                            "audio_duration": 0,
                                            "avg_bitrate": 609252,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/1/110/180/01e8d396b314171e01037001997e4c444c_180.mp4"
                                            ],
                                            "default_stream": 0,
                                            "duration": 19767,
                                            "format": "mp4",
                                            "fps": 60,
                                            "hdr_type": 0,
                                            "height": 1080,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/1/110/180/01e8d396b314171e01037001997e4c444c_180.mp4?sign=7f92ebb536b16fe7d9955c44c7e8292a&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "1"
                                            },
                                            "psnr": 44.18199920654297,
                                            "quality_type": "FHD",
                                            "rotate": 0,
                                            "size": 1505386,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "R265_MP4_1080P_180_android_high",
                                            "stream_type": 180,
                                            "video_bitrate": 603058,
                                            "video_codec": "hevc",
                                            "video_duration": 19766,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 78,
                                            "width": 1380
                                        }
                                    ],
                                    "h266": []
                                },
                                "user_level": 0,
                                "video": {
                                    "biz_id": "281707621116797837",
                                    "biz_name": 110,
                                    "bound": [
                                        {
                                            "h": 0,
                                            "w": 0,
                                            "x": 0,
                                            "y": 0
                                        }
                                    ],
                                    "drm_type": 0,
                                    "duration": 20,
                                    "hdr_type": 0,
                                    "height": 720,
                                    "md5": "7111b79e629e1c4807fe9910835bea78",
                                    "opaque1": {
                                        "audioClsInfo": "{}",
                                        "audioLevInfo": "{\"version\":\"3.0\"}",
                                        "bottomAvgLuma": "27",
                                        "domestic": "1",
                                        "hasHumanVoice": "false",
                                        "isSupportSubtitle": "false",
                                        "rightAvgLuma": "49",
                                        "topAvgLuma": "47"
                                    },
                                    "stream_types": [
                                        258,
                                        178,
                                        179,
                                        180
                                    ],
                                    "width": 920
                                },
                                "video_id": 137592432837793570
                            }
                        },
                        "widgets_context": "{\"video\":true,\"origin_video_key\":\"spectrum/1040g35831mqacgch4q0g5nic17kg89vaj8b395g\",\"flags\":{\"sound_track\":true},\"author_id\":\"5e4c09e900000000010027ea\",\"author_name\":\"AI科技观察员\",\"video_duration\":19}"
                    }
                },
                {
                    "model_type": "note",
                    "note": {
                        "advanced_widgets_groups": {
                            "groups": [
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "note_next_step",
                                        "second_jump_bar",
                                        "note_collection",
                                        "cooperate_binds",
                                        "rec_next_infos",
                                        "video_marks",
                                        "product_review",
                                        "related_search",
                                        "video_goods_cards",
                                        "cooperate_comment_component",
                                        "ads_goods_cards",
                                        "ads_comment_component",
                                        "goods_card_v2",
                                        "video_recommend_tag",
                                        "buyable_goods_card_v2",
                                        "cooperate_search_component",
                                        "ads_engage_bar",
                                        "challenge_card",
                                        "cooperate_engage_bar",
                                        "pgy_comment_component",
                                        "pgy_engage_bar",
                                        "related_recommend",
                                        "next_note_guide",
                                        "widgets_ndb",
                                        "pgy_bbc_exp",
                                        "brand_max_trailer",
                                        "super_activity",
                                        "note_nice_guide",
                                        "pin_search_highlights",
                                        "widgets_enhance",
                                        "packed_goods",
                                        "packed_buyable_goods",
                                        "widgets_ncb",
                                        "note_nice_compound",
                                        "live_shooting_flag",
                                        "widgets_nbb",
                                        "poi_declare",
                                        "async_group"
                                    ],
                                    "mode": 1
                                },
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "vote_stickers",
                                        "bullet_comment_lead",
                                        "note_search_box",
                                        "interact_pk",
                                        "interact_vote",
                                        "guide_heuristic",
                                        "guide_post",
                                        "video_foot_bar",
                                        "follow_guide",
                                        "share_to_msg",
                                        "note_share_prompt_v1",
                                        "note_share_prompt_v2",
                                        "group_share",
                                        "share_guide_bubble",
                                        "goods_enhance_component",
                                        "guide_navigator",
                                        "sync_group"
                                    ],
                                    "mode": 0
                                }
                            ]
                        },
                        "collected": false,
                        "collected_count": 7,
                        "comments_count": 0,
                        "corner_tag_info": [
                            {
                                "icon": "",
                                "location": -1,
                                "style": 0,
                                "text": "RARGeISlXbHn1rLqD1rnlLSdxtd9XRQUUOCXjEbwidNHBPc+Y5Oms74Ur88D0SHar7l4glHcSKAA/gpozPepDcTZNy2C85xnnc",
                                "text_en": "",
                                "type": "ubt_sig_token"
                            },
                            {
                                "icon": "http://picasso-static.xiaohongshu.com/fe-platform/e9b67af62f67d9d6cfac936f96ad10a85fdb868e.png",
                                "location": 5,
                                "style": 0,
                                "text": "5天前",
                                "text_en": "5 days ago",
                                "type": "publish_time"
                            }
                        ],
                        "cover_image_index": 0,
                        "debug_info_str": "",
                        "desc": "Ace-Step 音乐生成模型发布，并已在 ComfyUI 实现原生支持。该模型为开源项目，由 ACE Studio 与",
                        "extract_text_enabled": 0,
                        "geo_info": {
                            "distance": ""
                        },
                        "has_music": false,
                        "id": "68d49f44000000000e0336d9",
                        "images_list": [
                            {
                                "fileid": "spectrum/1040g0k031mralpid50005nic17kg89vavg6d6t8",
                                "height": 1080,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "spectrum/1040g0k031mralpid50005nic17kg89vavg6d6t8",
                                "url": "http://sns-na-i1.xhscdn.com/spectrum/1040g0k031mralpid50005nic17kg89vavg6d6t8?imageView2/2/w/576/format/webp/q/88|imageMogr2/strip&redImage/frame/0&ap=5&sc=SRH_PRV&sign=a812768d36c30a9f4e1f85c3d1c615e7&t=68db54f9",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/spectrum/1040g0k031mralpid50005nic17kg89vavg6d6t8?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=a812768d36c30a9f4e1f85c3d1c615e7&t=68db54f9",
                                "width": 1440
                            }
                        ],
                        "interaction_area": {
                            "status": false,
                            "text": "14",
                            "type": 1
                        },
                        "last_update_time": 0,
                        "liked": false,
                        "liked_count": 14,
                        "nice_count": 0,
                        "niced": false,
                        "note_attributes": [],
                        "result_from": "",
                        "shared_count": 4,
                        "tag_info": {
                            "title": "",
                            "type": ""
                        },
                        "timestamp": 1758764868,
                        "title": "Ace-Step登陆ComfyUI",
                        "type": "video",
                        "update_time": 1758764922000,
                        "user": {
                            "followed": false,
                            "images": "https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31ms9tc9l4u005nic17kg89vair8g6og?imageView2/2/w/80/format/jpg",
                            "nickname": "AI科技观察员",
                            "red_id": "790488722",
                            "red_official_verified": false,
                            "red_official_verify_type": 0,
                            "show_red_official_verify_icon": false,
                            "track_duration": 0,
                            "userid": "5e4c09e900000000010027ea"
                        },
                        "video_info_v2": {
                            "capa": {
                                "duration": 58,
                                "frame_ts": 0,
                                "is_upload": false,
                                "is_user_select": false
                            },
                            "consumer": {
                                "can_super_resolution": false
                            },
                            "image": {
                                "thumbnail": "http://sns-na-i1.xhscdn.com/frame/110/0/01e8d49f3c2b29f4001000000001997e8e3438_0.webp?imageView2/2/w/5000/h/5000/format/webp/q/90&ap=5&sc=SRH_ORG&sign=75028ba5166778b0cc77286a8c405e3d&t=68db54f9",
                                "thumbnail_dim": "http://sns-na-i1.xhscdn.com/frame/110/0/01e8d49f3c2b29f4001000000001997e8e3438_0.webp?imageView2/2/w/720/h/720/format/webp&ap=5&sc=SRH_SPRT&sign=75028ba5166778b0cc77286a8c405e3d&t=68db54f9"
                            },
                            "media": {
                                "stream": {
                                    "av1": [],
                                    "h264": [
                                        {
                                            "audio_bitrate": 56133,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 58281,
                                            "avg_bitrate": 540258,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/1/110/258/01e8d49f3c2b29f401037001997e8e4fdf_258.mp4"
                                            ],
                                            "default_stream": 0,
                                            "duration": 58283,
                                            "format": "mp4",
                                            "fps": 30,
                                            "hdr_type": 0,
                                            "height": 720,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/1/110/258/01e8d49f3c2b29f401037001997e8e4fdf_258.mp4?sign=9ce5b0f7a330a4c41f6760d125978370&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "0"
                                            },
                                            "psnr": 0,
                                            "quality_type": "HD",
                                            "rotate": 0,
                                            "size": 3935989,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "X264_MP4",
                                            "stream_type": 258,
                                            "video_bitrate": 477768,
                                            "video_codec": "h264",
                                            "video_duration": 58233,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 59,
                                            "width": 960
                                        }
                                    ],
                                    "h265": [
                                        {
                                            "audio_bitrate": 128306,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 58281,
                                            "avg_bitrate": 335684,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/1/110/114/01e8d49f3c2b29f401037001997e8edd72_114.mp4"
                                            ],
                                            "default_stream": 1,
                                            "duration": 58283,
                                            "format": "mp4",
                                            "fps": 30,
                                            "hdr_type": 0,
                                            "height": 720,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/1/110/114/01e8d49f3c2b29f401037001997e8edd72_114.mp4?sign=6a5e27282d0dade4df42be8c2fd20072&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "1"
                                            },
                                            "psnr": 49.98099899291992,
                                            "quality_type": "HD",
                                            "rotate": 0,
                                            "size": 2445588,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "R265_MP4_720P_114_android",
                                            "stream_type": 114,
                                            "video_bitrate": 200760,
                                            "video_codec": "hevc",
                                            "video_duration": 58233,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 62,
                                            "width": 960
                                        },
                                        {
                                            "audio_bitrate": 128306,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 58281,
                                            "avg_bitrate": 447333,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/1/110/115/01e8d49f3c2b29f401037001997e8ec8ca_115.mp4"
                                            ],
                                            "default_stream": 0,
                                            "duration": 58283,
                                            "format": "mp4",
                                            "fps": 30,
                                            "hdr_type": 0,
                                            "height": 1080,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/1/110/115/01e8d49f3c2b29f401037001997e8ec8ca_115.mp4?sign=961e1dda40cdc0b91d5c50013a6c311c&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "1"
                                            },
                                            "psnr": 50.80099868774414,
                                            "quality_type": "FHD",
                                            "rotate": 0,
                                            "size": 3258989,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "R265_MP4_1080P_115_and",
                                            "stream_type": 115,
                                            "video_bitrate": 312504,
                                            "video_codec": "hevc",
                                            "video_duration": 58233,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 73,
                                            "width": 1440
                                        }
                                    ],
                                    "h266": []
                                },
                                "user_level": 0,
                                "video": {
                                    "biz_id": "281708757220275929",
                                    "biz_name": 110,
                                    "bound": [
                                        {
                                            "h": 0,
                                            "w": 0,
                                            "x": 0,
                                            "y": 0
                                        }
                                    ],
                                    "drm_type": 0,
                                    "duration": 59,
                                    "hdr_type": 0,
                                    "height": 1080,
                                    "md5": "a41bb5a4beed024f0897c68b57fca29f",
                                    "opaque1": {
                                        "audioClsInfo": "{\"music_ratio\":0.9985001687570272,\"freesound_ratio\":0.1077990231008807,\"speech_ratio\":0.0}",
                                        "audioLevInfo": "{\"audio_quality_level\":\"E\",\"mos_overall\":3.9555,\"version\":\"3.0\"}",
                                        "bottomAvgLuma": "21",
                                        "domestic": "1",
                                        "hasHumanVoice": "false",
                                        "isSupportSubtitle": "false",
                                        "loudnorm": "{\"lra\":7.3,\"htp\":-2.16,\"hldn\":-16.12,\"ldn\":-15.38,\"thr\":-25.65}",
                                        "rightAvgLuma": "17",
                                        "topAvgLuma": "22"
                                    },
                                    "stream_types": [
                                        258,
                                        114,
                                        115
                                    ],
                                    "width": 1440
                                },
                                "video_id": 137593569009150450
                            }
                        },
                        "widgets_context": "{\"video\":true,\"origin_video_key\":\"spectrum/1040g0jg31mralpp552005nic17kg89va9b6p7o8\",\"flags\":{\"sound_track\":true},\"author_id\":\"5e4c09e900000000010027ea\",\"author_name\":\"AI科技观察员\",\"video_duration\":58}"
                    }
                },
                {
                    "model_type": "note",
                    "note": {
                        "advanced_widgets_groups": {
                            "groups": [
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "note_next_step",
                                        "second_jump_bar",
                                        "note_collection",
                                        "cooperate_binds",
                                        "rec_next_infos",
                                        "video_marks",
                                        "product_review",
                                        "related_search",
                                        "video_goods_cards",
                                        "cooperate_comment_component",
                                        "ads_goods_cards",
                                        "ads_comment_component",
                                        "goods_card_v2",
                                        "video_recommend_tag",
                                        "buyable_goods_card_v2",
                                        "cooperate_search_component",
                                        "ads_engage_bar",
                                        "challenge_card",
                                        "cooperate_engage_bar",
                                        "pgy_comment_component",
                                        "pgy_engage_bar",
                                        "related_recommend",
                                        "next_note_guide",
                                        "widgets_ndb",
                                        "pgy_bbc_exp",
                                        "brand_max_trailer",
                                        "super_activity",
                                        "note_nice_guide",
                                        "pin_search_highlights",
                                        "widgets_enhance",
                                        "packed_goods",
                                        "packed_buyable_goods",
                                        "widgets_ncb",
                                        "note_nice_compound",
                                        "live_shooting_flag",
                                        "widgets_nbb",
                                        "poi_declare",
                                        "async_group"
                                    ],
                                    "mode": 1
                                },
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "vote_stickers",
                                        "bullet_comment_lead",
                                        "note_search_box",
                                        "interact_pk",
                                        "interact_vote",
                                        "guide_heuristic",
                                        "guide_post",
                                        "video_foot_bar",
                                        "follow_guide",
                                        "share_to_msg",
                                        "note_share_prompt_v1",
                                        "note_share_prompt_v2",
                                        "group_share",
                                        "share_guide_bubble",
                                        "goods_enhance_component",
                                        "guide_navigator",
                                        "sync_group"
                                    ],
                                    "mode": 0
                                }
                            ]
                        },
                        "collected": false,
                        "collected_count": 78,
                        "comments_count": 0,
                        "corner_tag_info": [
                            {
                                "icon": "",
                                "location": -1,
                                "style": 0,
                                "text": "RARjTcczlIVrBCIhniRJUwYdFlI2XU9S00Ef3DF1t+9kRzDbUXn+JK8mhW2B9VP0D1fAoUVDb/xM0mRDs0w8cG8zrmejdea68Y",
                                "text_en": "",
                                "type": "ubt_sig_token"
                            },
                            {
                                "icon": "http://picasso-static.xiaohongshu.com/fe-platform/e9b67af62f67d9d6cfac936f96ad10a85fdb868e.png",
                                "location": 5,
                                "style": 0,
                                "text": "6天前",
                                "text_en": "6 days ago",
                                "type": "publish_time"
                            }
                        ],
                        "cover_image_index": 0,
                        "debug_info_str": "",
                        "desc": "一则帖子称谷歌发布免费工具 Opal，可在无需编写代码与复杂逻辑、零成本的情况下，快速搭建多款 AI 应用。作者表示自己",
                        "extract_text_enabled": 0,
                        "geo_info": {
                            "distance": ""
                        },
                        "has_music": false,
                        "id": "68d35b9d000000000e0250a4",
                        "images_list": [
                            {
                                "fileid": "spectrum/1040g34o31mq35fba52105nic17kg89va5v48770",
                                "height": 720,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "spectrum/1040g34o31mq35fba52105nic17kg89va5v48770",
                                "url": "http://sns-na-i1.xhscdn.com/spectrum/1040g34o31mq35fba52105nic17kg89va5v48770?imageView2/2/w/576/format/webp/q/88|imageMogr2/strip&redImage/frame/0&ap=5&sc=SRH_PRV&sign=a5c9195d49f483f2e9c21fd800e9fadd&t=68db54f9",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/spectrum/1040g34o31mq35fba52105nic17kg89va5v48770?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=a5c9195d49f483f2e9c21fd800e9fadd&t=68db54f9",
                                "width": 1280
                            }
                        ],
                        "interaction_area": {
                            "status": false,
                            "text": "42",
                            "type": 1
                        },
                        "last_update_time": 0,
                        "liked": false,
                        "liked_count": 42,
                        "nice_count": 0,
                        "niced": false,
                        "note_attributes": [],
                        "result_from": "",
                        "shared_count": 17,
                        "tag_info": {
                            "title": "",
                            "type": ""
                        },
                        "timestamp": 1758682013,
                        "title": "谷歌发布免费Opal，n8n承压",
                        "type": "video",
                        "update_time": 1758682265000,
                        "user": {
                            "followed": false,
                            "images": "https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31ms9tc9l4u005nic17kg89vair8g6og?imageView2/2/w/80/format/jpg",
                            "nickname": "AI科技观察员",
                            "red_id": "790488722",
                            "red_official_verified": false,
                            "red_official_verify_type": 0,
                            "show_red_official_verify_icon": false,
                            "track_duration": 0,
                            "userid": "5e4c09e900000000010027ea"
                        },
                        "video_info_v2": {
                            "capa": {
                                "duration": 697,
                                "frame_ts": 0,
                                "is_upload": false,
                                "is_user_select": false
                            },
                            "consumer": {
                                "can_super_resolution": false
                            },
                            "image": {
                                "thumbnail": "http://sns-na-i1.xhscdn.com/frame/110/0/01e8d35b9938bb9000100000000199799e0c33_0.webp?imageView2/2/w/5000/h/5000/format/webp/q/90&ap=5&sc=SRH_ORG&sign=aff8e2c711e41411d2669833d8a8ef39&t=68db54f9",
                                "thumbnail_dim": "http://sns-na-i1.xhscdn.com/frame/110/0/01e8d35b9938bb9000100000000199799e0c33_0.webp?imageView2/2/w/720/h/720/format/webp&ap=5&sc=SRH_SPRT&sign=aff8e2c711e41411d2669833d8a8ef39&t=68db54f9"
                            },
                            "media": {
                                "stream": {
                                    "av1": [],
                                    "h264": [
                                        {
                                            "audio_bitrate": 56011,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 697898,
                                            "avg_bitrate": 526138,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/1/110/258/01e8d35b9938bb90010370019979a00bd5_258.mp4"
                                            ],
                                            "default_stream": 0,
                                            "duration": 697899,
                                            "format": "mp4",
                                            "fps": 30,
                                            "hdr_type": 0,
                                            "height": 720,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/1/110/258/01e8d35b9938bb90010370019979a00bd5_258.mp4?sign=3c0d0aa9e752ba2253e8a023cf5297b0&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "0"
                                            },
                                            "psnr": 0,
                                            "quality_type": "HD",
                                            "rotate": 0,
                                            "size": 45898967,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "X264_MP4",
                                            "stream_type": 258,
                                            "video_bitrate": 463637,
                                            "video_codec": "h264",
                                            "video_duration": 697866,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 59,
                                            "width": 1280
                                        }
                                    ],
                                    "h265": [
                                        {
                                            "audio_bitrate": 128025,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 697898,
                                            "avg_bitrate": 405748,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/1/110/114/01e8d35b9938bb90010370019979a977ad_114.mp4"
                                            ],
                                            "default_stream": 1,
                                            "duration": 697899,
                                            "format": "mp4",
                                            "fps": 30,
                                            "hdr_type": 0,
                                            "height": 720,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/1/110/114/01e8d35b9938bb90010370019979a977ad_114.mp4?sign=a34c615ce60ae8812951e04f015d7877&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "1"
                                            },
                                            "psnr": 47.1150016784668,
                                            "quality_type": "HD",
                                            "rotate": 0,
                                            "size": 35396399,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "R265_MP4_720P_114_android",
                                            "stream_type": 114,
                                            "video_bitrate": 271147,
                                            "video_codec": "hevc",
                                            "video_duration": 697866,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 62,
                                            "width": 1280
                                        }
                                    ],
                                    "h266": []
                                },
                                "user_level": 0,
                                "video": {
                                    "biz_id": "281707367143985316",
                                    "biz_name": 110,
                                    "bound": [
                                        {
                                            "h": 0,
                                            "w": 0,
                                            "x": 0,
                                            "y": 0
                                        }
                                    ],
                                    "drm_type": 0,
                                    "duration": 698,
                                    "hdr_type": 0,
                                    "height": 720,
                                    "md5": "bbed74d2fc7b0072d5334fe7e86c988d",
                                    "opaque1": {
                                        "audioClsInfo": "{\"music_ratio\":0.0,\"freesound_ratio\":0.0,\"speech_ratio\":0.9955973655969406}",
                                        "audioLevInfo": "{\"audio_quality_level\":\"E+\",\"mos_overall\":4.4808,\"version\":\"3.0\"}",
                                        "bottomAvgLuma": "175",
                                        "domestic": "1",
                                        "hasHumanVoice": "true",
                                        "insertSubtitleLanguages": "[\"en-US\"]",
                                        "isSupportSubtitle": "true",
                                        "loudnorm": "{\"lra\":1.4,\"htp\":-11.38,\"hldn\":-25.48,\"ldn\":-25.35,\"thr\":-35.55}",
                                        "rightAvgLuma": "149",
                                        "topAvgLuma": "196",
                                        "videoLanguage": "[\"en-US\"]"
                                    },
                                    "stream_types": [
                                        258,
                                        114
                                    ],
                                    "width": 1280
                                },
                                "video_id": 137592179000916880
                            }
                        },
                        "widgets_context": "{\"video\":true,\"origin_video_key\":\"spectrum/1040g0jg31mq35fj5l2005nic17kg89va1uvi108\",\"flags\":{\"sound_track\":true},\"author_id\":\"5e4c09e900000000010027ea\",\"author_name\":\"AI科技观察员\",\"video_duration\":697}"
                    }
                },
                {
                    "model_type": "note",
                    "note": {
                        "advanced_widgets_groups": {
                            "groups": [
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "note_next_step",
                                        "second_jump_bar",
                                        "note_collection",
                                        "cooperate_binds",
                                        "rec_next_infos",
                                        "video_marks",
                                        "product_review",
                                        "related_search",
                                        "video_goods_cards",
                                        "cooperate_comment_component",
                                        "ads_goods_cards",
                                        "ads_comment_component",
                                        "goods_card_v2",
                                        "video_recommend_tag",
                                        "buyable_goods_card_v2",
                                        "cooperate_search_component",
                                        "ads_engage_bar",
                                        "challenge_card",
                                        "cooperate_engage_bar",
                                        "pgy_comment_component",
                                        "pgy_engage_bar",
                                        "related_recommend",
                                        "next_note_guide",
                                        "widgets_ndb",
                                        "pgy_bbc_exp",
                                        "brand_max_trailer",
                                        "super_activity",
                                        "note_nice_guide",
                                        "pin_search_highlights",
                                        "widgets_enhance",
                                        "packed_goods",
                                        "packed_buyable_goods",
                                        "widgets_ncb",
                                        "note_nice_compound",
                                        "live_shooting_flag",
                                        "widgets_nbb",
                                        "poi_declare",
                                        "async_group"
                                    ],
                                    "mode": 1
                                },
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "vote_stickers",
                                        "bullet_comment_lead",
                                        "note_search_box",
                                        "interact_pk",
                                        "interact_vote",
                                        "guide_heuristic",
                                        "guide_post",
                                        "video_foot_bar",
                                        "follow_guide",
                                        "share_to_msg",
                                        "note_share_prompt_v1",
                                        "note_share_prompt_v2",
                                        "group_share",
                                        "share_guide_bubble",
                                        "goods_enhance_component",
                                        "guide_navigator",
                                        "sync_group"
                                    ],
                                    "mode": 0
                                }
                            ]
                        },
                        "collected": false,
                        "collected_count": 3,
                        "comments_count": 0,
                        "corner_tag_info": [
                            {
                                "icon": "",
                                "location": -1,
                                "style": 0,
                                "text": "RAkqUnLbTDVtFI5UE2GDRMgyHRtNQ8YwuHs14EsXZ9pbUyelXdaMT5TpojE3EbcuvxNwDaNfdTL1WYQ/dUFnAzgq+lkobqNkoC",
                                "text_en": "",
                                "type": "ubt_sig_token"
                            },
                            {
                                "icon": "http://picasso-static.xiaohongshu.com/fe-platform/e9b67af62f67d9d6cfac936f96ad10a85fdb868e.png",
                                "location": 5,
                                "style": 0,
                                "text": "4天前",
                                "text_en": "4 days ago",
                                "type": "publish_time"
                            }
                        ],
                        "cover_image_index": 0,
                        "debug_info_str": "",
                        "desc": "ComfyUI新增OpenVINO自定义节点，面向英特尔硬件用户。该节点可在英特尔CPU、GPU与NPU上加速AI推理",
                        "extract_text_enabled": 0,
                        "geo_info": {
                            "distance": ""
                        },
                        "has_music": false,
                        "id": "68d52bd0000000000e0236f9",
                        "images_list": [
                            {
                                "fileid": "spectrum/1040g34o31mrrqpvpks105nic17kg89vat52lqgg",
                                "height": 1080,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "spectrum/1040g34o31mrrqpvpks105nic17kg89vat52lqgg",
                                "url": "http://sns-na-i1.xhscdn.com/spectrum/1040g34o31mrrqpvpks105nic17kg89vat52lqgg?imageView2/2/w/576/format/webp/q/88|imageMogr2/strip&redImage/frame/0&ap=5&sc=SRH_PRV&sign=ceae6571c4fb2848a01a0d989319491b&t=68db54f9",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/spectrum/1040g34o31mrrqpvpks105nic17kg89vat52lqgg?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=ceae6571c4fb2848a01a0d989319491b&t=68db54f9",
                                "width": 1920
                            }
                        ],
                        "interaction_area": {
                            "status": false,
                            "text": "2",
                            "type": 1
                        },
                        "last_update_time": 0,
                        "liked": false,
                        "liked_count": 2,
                        "nice_count": 0,
                        "niced": false,
                        "note_attributes": [],
                        "result_from": "",
                        "shared_count": 1,
                        "tag_info": {
                            "title": "",
                            "type": ""
                        },
                        "timestamp": 1758800848,
                        "title": "ComfyUI新增英特尔加速节点",
                        "type": "video",
                        "update_time": 1758800900000,
                        "user": {
                            "followed": false,
                            "images": "https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31ms9tc9l4u005nic17kg89vair8g6og?imageView2/2/w/80/format/jpg",
                            "nickname": "AI科技观察员",
                            "red_id": "790488722",
                            "red_official_verified": false,
                            "red_official_verify_type": 0,
                            "show_red_official_verify_icon": false,
                            "track_duration": 0,
                            "userid": "5e4c09e900000000010027ea"
                        },
                        "video_info_v2": {
                            "capa": {
                                "duration": 57,
                                "frame_ts": 0,
                                "is_upload": false,
                                "is_user_select": false
                            },
                            "consumer": {
                                "can_super_resolution": false
                            },
                            "image": {
                                "thumbnail": "http://sns-na-i1.xhscdn.com/frame/110/0/01e8d52bcb23aa180010000000019980b34055_0.webp?imageView2/2/w/5000/h/5000/format/webp/q/90&ap=5&sc=SRH_ORG&sign=fac467a016f0de5c939776dc20b8f989&t=68db54f9",
                                "thumbnail_dim": "http://sns-na-i1.xhscdn.com/frame/110/0/01e8d52bcb23aa180010000000019980b34055_0.webp?imageView2/2/w/720/h/720/format/webp&ap=5&sc=SRH_SPRT&sign=fac467a016f0de5c939776dc20b8f989&t=68db54f9"
                            },
                            "media": {
                                "stream": {
                                    "av1": [],
                                    "h264": [
                                        {
                                            "audio_bitrate": 56135,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 57585,
                                            "avg_bitrate": 870754,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/79/110/258/01e8d52bcb23aa184f0370019980b369e2_258.mp4"
                                            ],
                                            "default_stream": 0,
                                            "duration": 57586,
                                            "format": "mp4",
                                            "fps": 30,
                                            "hdr_type": 0,
                                            "height": 720,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/79/110/258/01e8d52bcb23aa184f0370019980b369e2_258.mp4?sign=6603e373f45fc2b43b9e735df54d7b20&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "0"
                                            },
                                            "psnr": 0,
                                            "quality_type": "HD",
                                            "rotate": 0,
                                            "size": 6267908,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "X264_MP4",
                                            "stream_type": 258,
                                            "video_bitrate": 808679,
                                            "video_codec": "h264",
                                            "video_duration": 57533,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 59,
                                            "width": 1280
                                        }
                                    ],
                                    "h265": [
                                        {
                                            "audio_bitrate": 128309,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 57585,
                                            "avg_bitrate": 504861,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/79/110/114/01e8d52bcb23aa184f0370019980b43b33_114.mp4"
                                            ],
                                            "default_stream": 1,
                                            "duration": 57586,
                                            "format": "mp4",
                                            "fps": 30,
                                            "hdr_type": 0,
                                            "height": 720,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/79/110/114/01e8d52bcb23aa184f0370019980b43b33_114.mp4?sign=7fd0bb390db2942353a3a43486ccbae3&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "1"
                                            },
                                            "psnr": 44.369998931884766,
                                            "quality_type": "HD",
                                            "rotate": 0,
                                            "size": 3634116,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "R265_MP4_720P_114_android",
                                            "stream_type": 114,
                                            "video_bitrate": 370095,
                                            "video_codec": "hevc",
                                            "video_duration": 57533,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 62,
                                            "width": 1280
                                        },
                                        {
                                            "audio_bitrate": 128309,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 57585,
                                            "avg_bitrate": 857900,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/1/110/115/01e8d52bcb23aa18010370019980b837b2_115.mp4"
                                            ],
                                            "default_stream": 0,
                                            "duration": 57586,
                                            "format": "mp4",
                                            "fps": 30,
                                            "hdr_type": 0,
                                            "height": 1080,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/1/110/115/01e8d52bcb23aa18010370019980b837b2_115.mp4?sign=126d04baed58af7a74738c6cf4772cf1&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "1"
                                            },
                                            "psnr": 45.10100173950195,
                                            "quality_type": "FHD",
                                            "rotate": 0,
                                            "size": 6175384,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "R265_MP4_1080P_115_and",
                                            "stream_type": 115,
                                            "video_bitrate": 723459,
                                            "video_codec": "hevc",
                                            "video_duration": 57533,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 73,
                                            "width": 1920
                                        }
                                    ],
                                    "h266": []
                                },
                                "user_level": 0,
                                "video": {
                                    "biz_id": "281709360864442105",
                                    "biz_name": 110,
                                    "bound": [
                                        {
                                            "h": 0,
                                            "w": 0,
                                            "x": 0,
                                            "y": 0
                                        }
                                    ],
                                    "drm_type": 0,
                                    "duration": 58,
                                    "hdr_type": 0,
                                    "height": 1080,
                                    "md5": "c2ff8175009de88f362b3b5379c298f2",
                                    "opaque1": {
                                        "audioClsInfo": "{\"music_ratio\":0.9956193973082285,\"freesound_ratio\":0.0,\"speech_ratio\":0.0}",
                                        "audioLevInfo": "{\"audio_quality_level\":\"E\",\"mos_overall\":3.9757,\"version\":\"3.0\"}",
                                        "bottomAvgLuma": "66",
                                        "domestic": "1",
                                        "hasHumanVoice": "false",
                                        "isSupportSubtitle": "false",
                                        "loudnorm": "{\"lra\":10.6,\"htp\":-8.83,\"hldn\":-20.78,\"ldn\":-20.75,\"thr\":-31.41}",
                                        "rightAvgLuma": "63",
                                        "topAvgLuma": "55"
                                    },
                                    "stream_types": [
                                        258,
                                        114,
                                        115
                                    ],
                                    "width": 1920
                                },
                                "video_id": 137594172703222300
                            }
                        },
                        "widgets_context": "{\"video\":true,\"origin_video_key\":\"spectrum/1040g35831mrrqqbjl0105nic17kg89vaciec32g\",\"flags\":{\"sound_track\":true},\"author_id\":\"5e4c09e900000000010027ea\",\"author_name\":\"AI科技观察员\",\"video_duration\":57}"
                    }
                },
                {
                    "model_type": "note",
                    "note": {
                        "advanced_widgets_groups": {
                            "groups": [
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "note_next_step",
                                        "second_jump_bar",
                                        "cooperate_binds",
                                        "note_collection",
                                        "rec_next_infos",
                                        "image_stickers",
                                        "image_filters",
                                        "product_review",
                                        "related_search",
                                        "cooperate_comment_component",
                                        "image_goods_cards",
                                        "ads_goods_cards",
                                        "ads_comment_component",
                                        "goods_card_v2",
                                        "image_template",
                                        "buyable_goods_card_v2",
                                        "ads_engage_bar",
                                        "challenge_card",
                                        "cooperate_engage_bar",
                                        "guide_post",
                                        "pgy_comment_component",
                                        "pgy_engage_bar",
                                        "bar_below_image",
                                        "aigc_collection",
                                        "co_produce",
                                        "widgets_ndb",
                                        "next_note_guide",
                                        "pgy_bbc_exp",
                                        "async_group",
                                        "super_activity",
                                        "widgets_enhance",
                                        "music_player",
                                        "soundtrack_player"
                                    ],
                                    "mode": 1
                                },
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "vote_stickers",
                                        "bullet_comment_lead",
                                        "note_search_box",
                                        "interact_pk",
                                        "interact_vote",
                                        "guide_heuristic",
                                        "share_to_msg",
                                        "follow_guide",
                                        "note_share_prompt_v1",
                                        "sync_group",
                                        "group_share",
                                        "share_guide_bubble",
                                        "widgets_share",
                                        "guide_navigator"
                                    ],
                                    "mode": 0
                                }
                            ]
                        },
                        "collected": false,
                        "collected_count": 21,
                        "comments_count": 0,
                        "corner_tag_info": [
                            {
                                "icon": "",
                                "location": -1,
                                "style": 0,
                                "text": "RA0awOd67y+TIcFvqJBofgi8GxhO/6lZIHmd65V18GJ3ENPNLM7vzpng2smMW1Yh4aVOHyRGaxsAkqeGgeIdJBo2XFchpJrQZ3",
                                "text_en": "",
                                "type": "ubt_sig_token"
                            },
                            {
                                "icon": "http://picasso-static.xiaohongshu.com/fe-platform/e9b67af62f67d9d6cfac936f96ad10a85fdb868e.png",
                                "location": 5,
                                "style": 0,
                                "text": "09-12",
                                "text_en": "09-12",
                                "type": "publish_time"
                            }
                        ],
                        "cover_image_index": 0,
                        "debug_info_str": "",
                        "desc": "最近MIT开放了完全免费的生成式AI课程，整整7小时视频内容，从基础概念到实战应用全部覆盖。我花了一周时间学完，把精华内",
                        "extract_text_enabled": 0,
                        "geo_info": {
                            "distance": ""
                        },
                        "has_music": false,
                        "id": "68c3715b000000001c030342",
                        "images_list": [
                            {
                                "fileid": "spectrum/1040g34o31mahq5f252105nic17kg89vasue2ifg",
                                "height": 900,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "spectrum/1040g34o31mahq5f252105nic17kg89vasue2ifg",
                                "url": "http://sns-na-i1.xhscdn.com/spectrum/1040g34o31mahq5f252105nic17kg89vasue2ifg?imageView2/2/w/576/format/webp/q/88|imageMogr2/strip&redImage/frame/0&ap=5&sc=SRH_PRV&sign=0ec3f8f13320ca59140d812e8e988803&t=68db54f9",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/spectrum/1040g34o31mahq5f252105nic17kg89vasue2ifg?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=0ec3f8f13320ca59140d812e8e988803&t=68db54f9",
                                "width": 878
                            }
                        ],
                        "interaction_area": {
                            "status": false,
                            "text": "15",
                            "type": 1
                        },
                        "last_update_time": 0,
                        "liked": false,
                        "liked_count": 15,
                        "nice_count": 0,
                        "niced": false,
                        "note_attributes": [],
                        "result_from": "",
                        "shared_count": 4,
                        "tag_info": {
                            "title": "",
                            "type": ""
                        },
                        "timestamp": 1757639003,
                        "title": "MIT免费AI课｜7小时掌握生成式AI",
                        "type": "normal",
                        "update_time": 1757639044000,
                        "user": {
                            "followed": false,
                            "images": "https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31ms9tc9l4u005nic17kg89vair8g6og?imageView2/2/w/80/format/jpg",
                            "nickname": "AI科技观察员",
                            "red_id": "790488722",
                            "red_official_verified": false,
                            "red_official_verify_type": 0,
                            "show_red_official_verify_icon": false,
                            "track_duration": 0,
                            "userid": "5e4c09e900000000010027ea"
                        },
                        "widgets_context": "{\"flags\":{},\"author_id\":\"5e4c09e900000000010027ea\",\"author_name\":\"AI科技观察员\"}"
                    }
                },
                {
                    "model_type": "note",
                    "note": {
                        "advanced_widgets_groups": {
                            "groups": [
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "note_next_step",
                                        "second_jump_bar",
                                        "note_collection",
                                        "cooperate_binds",
                                        "rec_next_infos",
                                        "video_marks",
                                        "product_review",
                                        "related_search",
                                        "video_goods_cards",
                                        "cooperate_comment_component",
                                        "ads_goods_cards",
                                        "ads_comment_component",
                                        "goods_card_v2",
                                        "video_recommend_tag",
                                        "buyable_goods_card_v2",
                                        "cooperate_search_component",
                                        "ads_engage_bar",
                                        "challenge_card",
                                        "cooperate_engage_bar",
                                        "pgy_comment_component",
                                        "pgy_engage_bar",
                                        "related_recommend",
                                        "next_note_guide",
                                        "widgets_ndb",
                                        "pgy_bbc_exp",
                                        "brand_max_trailer",
                                        "super_activity",
                                        "note_nice_guide",
                                        "pin_search_highlights",
                                        "widgets_enhance",
                                        "packed_goods",
                                        "packed_buyable_goods",
                                        "widgets_ncb",
                                        "note_nice_compound",
                                        "live_shooting_flag",
                                        "widgets_nbb",
                                        "poi_declare",
                                        "async_group"
                                    ],
                                    "mode": 1
                                },
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "vote_stickers",
                                        "bullet_comment_lead",
                                        "note_search_box",
                                        "interact_pk",
                                        "interact_vote",
                                        "guide_heuristic",
                                        "guide_post",
                                        "video_foot_bar",
                                        "follow_guide",
                                        "share_to_msg",
                                        "note_share_prompt_v1",
                                        "note_share_prompt_v2",
                                        "group_share",
                                        "share_guide_bubble",
                                        "goods_enhance_component",
                                        "guide_navigator",
                                        "sync_group"
                                    ],
                                    "mode": 0
                                }
                            ]
                        },
                        "collected": false,
                        "collected_count": 1,
                        "comments_count": 0,
                        "corner_tag_info": [
                            {
                                "icon": "",
                                "location": -1,
                                "style": 0,
                                "text": "RA+7WLplT3//YDWKnZlSN5yQUe2cVVOd8MSNElMU31KJTUpLmt/Kx6EUgXqodj3ncQx6j8JJ1NMj5xlseS2EE3PENfEWW79aBm",
                                "text_en": "",
                                "type": "ubt_sig_token"
                            },
                            {
                                "icon": "http://picasso-static.xiaohongshu.com/fe-platform/e9b67af62f67d9d6cfac936f96ad10a85fdb868e.png",
                                "location": 5,
                                "style": 0,
                                "text": "2天前",
                                "text_en": "2 days ago",
                                "type": "publish_time"
                            }
                        ],
                        "cover_image_index": 0,
                        "debug_info_str": "",
                        "desc": "Ilya Sutskever讨论了将AI与人类与生物智能对比，强调大脑的高度可塑性与通用性。案例包括儿童在切除半个大脑后",
                        "extract_text_enabled": 0,
                        "geo_info": {
                            "distance": ""
                        },
                        "has_music": false,
                        "id": "68d77ca5000000000e0262ce",
                        "images_list": [
                            {
                                "fileid": "spectrum/1040g0k031mu46hgjl0005nic17kg89vafccc52g",
                                "height": 1080,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "spectrum/1040g0k031mu46hgjl0005nic17kg89vafccc52g",
                                "url": "http://sns-na-i1.xhscdn.com/spectrum/1040g0k031mu46hgjl0005nic17kg89vafccc52g?imageView2/2/w/576/format/webp/q/88|imageMogr2/strip&redImage/frame/0&ap=5&sc=SRH_PRV&sign=678133c5ce0cffa7ec553009d9d13018&t=68db54f9",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/spectrum/1040g0k031mu46hgjl0005nic17kg89vafccc52g?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=678133c5ce0cffa7ec553009d9d13018&t=68db54f9",
                                "width": 1920
                            }
                        ],
                        "interaction_area": {
                            "status": false,
                            "text": "2",
                            "type": 1
                        },
                        "last_update_time": 0,
                        "liked": false,
                        "liked_count": 2,
                        "nice_count": 0,
                        "niced": false,
                        "note_attributes": [],
                        "result_from": "",
                        "shared_count": 1,
                        "tag_info": {
                            "title": "",
                            "type": ""
                        },
                        "timestamp": 1758952613,
                        "title": "AI与大脑共享通用架构",
                        "type": "video",
                        "update_time": 1758952668000,
                        "user": {
                            "followed": false,
                            "images": "https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31ms9tc9l4u005nic17kg89vair8g6og?imageView2/2/w/80/format/jpg",
                            "nickname": "AI科技观察员",
                            "red_id": "790488722",
                            "red_official_verified": false,
                            "red_official_verify_type": 0,
                            "show_red_official_verify_icon": false,
                            "track_duration": 0,
                            "userid": "5e4c09e900000000010027ea"
                        },
                        "video_info_v2": {
                            "capa": {
                                "duration": 90,
                                "frame_ts": 0,
                                "is_upload": false,
                                "is_user_select": false
                            },
                            "consumer": {
                                "can_super_resolution": false
                            },
                            "image": {
                                "thumbnail": "http://sns-na-i1.xhscdn.com/frame/110/0/01e8d77c9e178e7a0010000000019989bf0252_0.webp?imageView2/2/w/5000/h/5000/format/webp/q/90&ap=5&sc=SRH_ORG&sign=ef51ce9e48b3e90b00b08c066b7c6faa&t=68db54f9",
                                "thumbnail_dim": "http://sns-na-i1.xhscdn.com/frame/110/0/01e8d77c9e178e7a0010000000019989bf0252_0.webp?imageView2/2/w/720/h/720/format/webp&ap=5&sc=SRH_SPRT&sign=ef51ce9e48b3e90b00b08c066b7c6faa&t=68db54f9"
                            },
                            "media": {
                                "stream": {
                                    "av1": [],
                                    "h264": [
                                        {
                                            "audio_bitrate": 56106,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 90090,
                                            "avg_bitrate": 721499,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/79/110/258/01e8d77c9e178e7a4f0370019989bf468d_258.mp4"
                                            ],
                                            "default_stream": 0,
                                            "duration": 90100,
                                            "format": "mp4",
                                            "fps": 30,
                                            "hdr_type": 0,
                                            "height": 720,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/79/110/258/01e8d77c9e178e7a4f0370019989bf468d_258.mp4?sign=d06b8d5243b5f1b285871724e4abb46d&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "0"
                                            },
                                            "psnr": 0,
                                            "quality_type": "HD",
                                            "rotate": 0,
                                            "size": 8125886,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "X264_MP4",
                                            "stream_type": 258,
                                            "video_bitrate": 658851,
                                            "video_codec": "h264",
                                            "video_duration": 90100,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 59,
                                            "width": 1280
                                        }
                                    ],
                                    "h265": [
                                        {
                                            "audio_bitrate": 128151,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 90090,
                                            "avg_bitrate": 598126,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/79/110/114/01e8d77c9e178e7a4f0370019989c0f1be_114.mp4"
                                            ],
                                            "default_stream": 1,
                                            "duration": 90091,
                                            "format": "mp4",
                                            "fps": 59,
                                            "hdr_type": 0,
                                            "height": 720,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/79/110/114/01e8d77c9e178e7a4f0370019989c0f1be_114.mp4?sign=d7e5d57bcae49d7251454648c463d5d8&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "1"
                                            },
                                            "psnr": 44.130001068115234,
                                            "quality_type": "HD",
                                            "rotate": 0,
                                            "size": 6735727,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "R265_MP4_720P_114_android",
                                            "stream_type": 114,
                                            "video_bitrate": 460058,
                                            "video_codec": "hevc",
                                            "video_duration": 90050,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 62,
                                            "width": 1280
                                        },
                                        {
                                            "audio_bitrate": 128151,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 90090,
                                            "avg_bitrate": 801173,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/1/110/115/01e8d77c9e178e7a010370019989c77794_115.mp4"
                                            ],
                                            "default_stream": 0,
                                            "duration": 90091,
                                            "format": "mp4",
                                            "fps": 59,
                                            "hdr_type": 0,
                                            "height": 1080,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/1/110/115/01e8d77c9e178e7a010370019989c77794_115.mp4?sign=2800e622a2a236dfa1a277501627477b&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "1"
                                            },
                                            "psnr": 44.98899841308594,
                                            "quality_type": "FHD",
                                            "rotate": 0,
                                            "size": 9022315,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "R265_MP4_1080P_115_and",
                                            "stream_type": 115,
                                            "video_bitrate": 663198,
                                            "video_codec": "hevc",
                                            "video_duration": 90050,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 73,
                                            "width": 1920
                                        }
                                    ],
                                    "h266": []
                                },
                                "user_level": 0,
                                "video": {
                                    "biz_id": "281711907058639566",
                                    "biz_name": 110,
                                    "bound": [
                                        {
                                            "h": 0,
                                            "w": 0,
                                            "x": 0,
                                            "y": 0
                                        }
                                    ],
                                    "drm_type": 0,
                                    "duration": 91,
                                    "hdr_type": 0,
                                    "height": 1080,
                                    "md5": "e72e208391d05be70579e555e7d05e33",
                                    "opaque1": {
                                        "audioClsInfo": "{\"music_ratio\":0.0,\"freesound_ratio\":0.0021398002598692315,\"speech_ratio\":0.949714682005294}",
                                        "audioLevInfo": "{\"audio_quality_level\":\"E\",\"mos_overall\":3.8148,\"version\":\"3.0\"}",
                                        "bottomAvgLuma": "93",
                                        "domestic": "1",
                                        "hasHumanVoice": "true",
                                        "insertSubtitleLanguages": "[\"en-US\"]",
                                        "isSupportSubtitle": "true",
                                        "loudnorm": "{\"lra\":4.4,\"htp\":1.72,\"hldn\":-6.34,\"ldn\":-7.0,\"thr\":-17.63}",
                                        "rightAvgLuma": "99",
                                        "topAvgLuma": "91",
                                        "videoLanguage": "[\"en-US\"]"
                                    },
                                    "stream_types": [
                                        258,
                                        114,
                                        115
                                    ],
                                    "width": 1920
                                },
                                "video_id": 137596718863060600
                            }
                        },
                        "widgets_context": "{\"video\":true,\"origin_video_key\":\"spectrum/1040g35831mu46htn50105nic17kg89vacrlo9g8\",\"flags\":{\"sound_track\":true},\"author_id\":\"5e4c09e900000000010027ea\",\"author_name\":\"AI科技观察员\",\"video_duration\":90}"
                    }
                },
                {
                    "model_type": "note",
                    "note": {
                        "advanced_widgets_groups": {
                            "groups": [
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "note_next_step",
                                        "second_jump_bar",
                                        "note_collection",
                                        "cooperate_binds",
                                        "rec_next_infos",
                                        "video_marks",
                                        "product_review",
                                        "related_search",
                                        "video_goods_cards",
                                        "cooperate_comment_component",
                                        "ads_goods_cards",
                                        "ads_comment_component",
                                        "goods_card_v2",
                                        "video_recommend_tag",
                                        "buyable_goods_card_v2",
                                        "cooperate_search_component",
                                        "ads_engage_bar",
                                        "challenge_card",
                                        "cooperate_engage_bar",
                                        "pgy_comment_component",
                                        "pgy_engage_bar",
                                        "related_recommend",
                                        "next_note_guide",
                                        "widgets_ndb",
                                        "pgy_bbc_exp",
                                        "brand_max_trailer",
                                        "super_activity",
                                        "note_nice_guide",
                                        "pin_search_highlights",
                                        "widgets_enhance",
                                        "packed_goods",
                                        "packed_buyable_goods",
                                        "widgets_ncb",
                                        "note_nice_compound",
                                        "live_shooting_flag",
                                        "widgets_nbb",
                                        "poi_declare",
                                        "async_group"
                                    ],
                                    "mode": 1
                                },
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "vote_stickers",
                                        "bullet_comment_lead",
                                        "note_search_box",
                                        "interact_pk",
                                        "interact_vote",
                                        "guide_heuristic",
                                        "guide_post",
                                        "video_foot_bar",
                                        "follow_guide",
                                        "share_to_msg",
                                        "note_share_prompt_v1",
                                        "note_share_prompt_v2",
                                        "group_share",
                                        "share_guide_bubble",
                                        "goods_enhance_component",
                                        "guide_navigator",
                                        "sync_group"
                                    ],
                                    "mode": 0
                                }
                            ]
                        },
                        "collected": false,
                        "collected_count": 6,
                        "comments_count": 1,
                        "corner_tag_info": [
                            {
                                "icon": "",
                                "location": -1,
                                "style": 0,
                                "text": "RA1nnahVDtSQM1JO2E7+VglTzvQRKlcwkD515Z/6SwOyImFXqQt94g/n6xu8ITOxTGytQFr8HY2D+9Q/R3ZSeLcjJreofcMjN6",
                                "text_en": "",
                                "type": "ubt_sig_token"
                            },
                            {
                                "icon": "http://picasso-static.xiaohongshu.com/fe-platform/e9b67af62f67d9d6cfac936f96ad10a85fdb868e.png",
                                "location": 5,
                                "style": 0,
                                "text": "09-21",
                                "text_en": "09-21",
                                "type": "publish_time"
                            }
                        ],
                        "cover_image_index": 0,
                        "debug_info_str": "",
                        "desc": "借助AI视频探索古画“幕后”，呈现出一种独特而吸引人的观看体验。通过动态生成与放大细节，观众得以窥见画作的层次、笔触与结",
                        "extract_text_enabled": 0,
                        "geo_info": {
                            "distance": ""
                        },
                        "has_music": false,
                        "id": "68cfd781000000000e021de9",
                        "images_list": [
                            {
                                "fileid": "spectrum/1040g0k031mml9f7okq705nic17kg89vavpukgb0",
                                "height": 1536,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "spectrum/1040g0k031mml9f7okq705nic17kg89vavpukgb0",
                                "url": "http://sns-na-i1.xhscdn.com/spectrum/1040g0k031mml9f7okq705nic17kg89vavpukgb0?imageView2/2/w/576/format/webp/q/88|imageMogr2/strip&redImage/frame/0&ap=5&sc=SRH_PRV&sign=73b8c219ebe81235b9903262f4b3f455&t=68db54f9",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/spectrum/1040g0k031mml9f7okq705nic17kg89vavpukgb0?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=73b8c219ebe81235b9903262f4b3f455&t=68db54f9",
                                "width": 886
                            }
                        ],
                        "interaction_area": {
                            "status": false,
                            "text": "8",
                            "type": 1
                        },
                        "last_update_time": 0,
                        "liked": false,
                        "liked_count": 8,
                        "nice_count": 0,
                        "niced": false,
                        "note_attributes": [],
                        "result_from": "",
                        "shared_count": 1,
                        "tag_info": {
                            "title": "",
                            "type": ""
                        },
                        "timestamp": 1758451585,
                        "title": "AI视频探古画的奇异魅力",
                        "type": "video",
                        "update_time": 1758451637000,
                        "user": {
                            "followed": false,
                            "images": "https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31ms9tc9l4u005nic17kg89vair8g6og?imageView2/2/w/80/format/jpg",
                            "nickname": "AI科技观察员",
                            "red_id": "790488722",
                            "red_official_verified": false,
                            "red_official_verify_type": 0,
                            "show_red_official_verify_icon": false,
                            "track_duration": 0,
                            "userid": "5e4c09e900000000010027ea"
                        },
                        "video_info_v2": {
                            "capa": {
                                "duration": 11,
                                "frame_ts": 0,
                                "is_upload": false,
                                "is_user_select": false
                            },
                            "consumer": {
                                "can_super_resolution": false
                            },
                            "image": {
                                "thumbnail": "http://sns-na-i1.xhscdn.com/frame/110/0/01e8cfd77723b511001000000001996be1e284_0.webp?imageView2/2/w/5000/h/5000/format/webp/q/90&ap=5&sc=SRH_ORG&sign=233490f50238e388810e257bba903370&t=68db54f9",
                                "thumbnail_dim": "http://sns-na-i1.xhscdn.com/frame/110/0/01e8cfd77723b511001000000001996be1e284_0.webp?imageView2/2/w/720/h/720/format/webp&ap=5&sc=SRH_SPRT&sign=233490f50238e388810e257bba903370&t=68db54f9"
                            },
                            "media": {
                                "stream": {
                                    "av1": [],
                                    "h264": [
                                        {
                                            "audio_bitrate": 56724,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 11609,
                                            "avg_bitrate": 1573630,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/79/110/258/01e8cfd77723b5114f037001996be1ebb6_258.mp4"
                                            ],
                                            "default_stream": 0,
                                            "duration": 11610,
                                            "format": "mp4",
                                            "fps": 30,
                                            "hdr_type": 0,
                                            "height": 1248,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/79/110/258/01e8cfd77723b5114f037001996be1ebb6_258.mp4?sign=7a11ec3fcbfc689b179f440dad4266b6&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "0"
                                            },
                                            "psnr": 0,
                                            "quality_type": "HD",
                                            "rotate": 0,
                                            "size": 2283731,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "X264_MP4",
                                            "stream_type": 258,
                                            "video_bitrate": 1514602,
                                            "video_codec": "h264",
                                            "video_duration": 11566,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 59,
                                            "width": 720
                                        }
                                    ],
                                    "h265": [
                                        {
                                            "audio_bitrate": 129536,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 11609,
                                            "avg_bitrate": 816988,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/79/110/114/01e8cfd77723b5114f037001996be21258_114.mp4"
                                            ],
                                            "default_stream": 1,
                                            "duration": 11610,
                                            "format": "mp4",
                                            "fps": 36,
                                            "hdr_type": 0,
                                            "height": 1248,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/79/110/114/01e8cfd77723b5114f037001996be21258_114.mp4?sign=79aa3a76bc82d96f0f40aa8318c076b3&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "1"
                                            },
                                            "psnr": 43.691001892089844,
                                            "quality_type": "HD",
                                            "rotate": 0,
                                            "size": 1185654,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "R265_MP4_720P_114_android",
                                            "stream_type": 114,
                                            "video_bitrate": 687794,
                                            "video_codec": "hevc",
                                            "video_duration": 11466,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 62,
                                            "width": 720
                                        }
                                    ],
                                    "h266": []
                                },
                                "user_level": 0,
                                "video": {
                                    "biz_id": "281703501203643881",
                                    "biz_name": 110,
                                    "bound": [
                                        {
                                            "h": 0,
                                            "w": 0,
                                            "x": 0,
                                            "y": 0
                                        }
                                    ],
                                    "drm_type": 0,
                                    "duration": 12,
                                    "hdr_type": 0,
                                    "height": 1536,
                                    "md5": "dc87371beaed1dc1d38fc933290f0ca7",
                                    "opaque1": {
                                        "audioClsInfo": "{\"music_ratio\":0.046712798727266545,\"freesound_ratio\":0.9870241360705765,\"speech_ratio\":0.1384082925252342}",
                                        "audioLevInfo": "{\"version\":\"3.0\"}",
                                        "bottomAvgLuma": "46",
                                        "domestic": "1",
                                        "hasHumanVoice": "false",
                                        "isSupportSubtitle": "false",
                                        "loudnorm": "{\"lra\":2.8,\"htp\":-0.5,\"hldn\":-14.55,\"ldn\":-14.38,\"thr\":-24.44}",
                                        "rightAvgLuma": "50",
                                        "topAvgLuma": "60"
                                    },
                                    "stream_types": [
                                        258,
                                        114
                                    ],
                                    "width": 886
                                },
                                "video_id": 137588312958547220
                            }
                        },
                        "video_preview_type": "full_vertical_screen",
                        "widgets_context": "{\"video\":true,\"origin_video_key\":\"spectrum/1040g35831mml9fkel20g5nic17kg89vaj2h0ad8\",\"flags\":{\"sound_track\":true},\"author_id\":\"5e4c09e900000000010027ea\",\"author_name\":\"AI科技观察员\",\"video_duration\":11}"
                    }
                },
                {
                    "model_type": "note",
                    "note": {
                        "advanced_widgets_groups": {
                            "groups": [
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "note_next_step",
                                        "second_jump_bar",
                                        "note_collection",
                                        "cooperate_binds",
                                        "rec_next_infos",
                                        "video_marks",
                                        "product_review",
                                        "related_search",
                                        "video_goods_cards",
                                        "cooperate_comment_component",
                                        "ads_goods_cards",
                                        "ads_comment_component",
                                        "goods_card_v2",
                                        "video_recommend_tag",
                                        "buyable_goods_card_v2",
                                        "cooperate_search_component",
                                        "ads_engage_bar",
                                        "challenge_card",
                                        "cooperate_engage_bar",
                                        "pgy_comment_component",
                                        "pgy_engage_bar",
                                        "related_recommend",
                                        "next_note_guide",
                                        "widgets_ndb",
                                        "pgy_bbc_exp",
                                        "brand_max_trailer",
                                        "super_activity",
                                        "note_nice_guide",
                                        "pin_search_highlights",
                                        "widgets_enhance",
                                        "packed_goods",
                                        "packed_buyable_goods",
                                        "widgets_ncb",
                                        "note_nice_compound",
                                        "live_shooting_flag",
                                        "widgets_nbb",
                                        "poi_declare",
                                        "async_group"
                                    ],
                                    "mode": 1
                                },
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "vote_stickers",
                                        "bullet_comment_lead",
                                        "note_search_box",
                                        "interact_pk",
                                        "interact_vote",
                                        "guide_heuristic",
                                        "guide_post",
                                        "video_foot_bar",
                                        "follow_guide",
                                        "share_to_msg",
                                        "note_share_prompt_v1",
                                        "note_share_prompt_v2",
                                        "group_share",
                                        "share_guide_bubble",
                                        "goods_enhance_component",
                                        "guide_navigator",
                                        "sync_group"
                                    ],
                                    "mode": 0
                                }
                            ]
                        },
                        "collected": false,
                        "collected_count": 0,
                        "comments_count": 0,
                        "corner_tag_info": [
                            {
                                "icon": "",
                                "location": -1,
                                "style": 0,
                                "text": "RAIBDJGlV4/Xrkt834lssWwVPUgIBjd8UJS/t2UY+NuMqkidYAN7u76I7FAWStD57OLtAaT4AS3tsQWfPl37uRTnchHLS95fWc",
                                "text_en": "",
                                "type": "ubt_sig_token"
                            },
                            {
                                "icon": "http://picasso-static.xiaohongshu.com/fe-platform/e9b67af62f67d9d6cfac936f96ad10a85fdb868e.png",
                                "location": 5,
                                "style": 0,
                                "text": "4天前",
                                "text_en": "4 days ago",
                                "type": "publish_time"
                            }
                        ],
                        "cover_image_index": 0,
                        "debug_info_str": "",
                        "desc": "一款名为Medeo_AI的工具宣称可将旧博客、文章和草稿在数分钟内转换为高质量视频。其卖点是无需剪辑与时间轴操作，降低制",
                        "extract_text_enabled": 0,
                        "geo_info": {
                            "distance": ""
                        },
                        "has_music": false,
                        "id": "68d501bd000000001003edaf",
                        "images_list": [
                            {
                                "fileid": "spectrum/1040g34o31mrmmed64s105nic17kg89va0ptka2g",
                                "height": 1280,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "spectrum/1040g34o31mrmmed64s105nic17kg89va0ptka2g",
                                "url": "http://sns-na-i1.xhscdn.com/spectrum/1040g34o31mrmmed64s105nic17kg89va0ptka2g?imageView2/2/w/576/format/webp/q/88|imageMogr2/strip&redImage/frame/0&ap=5&sc=SRH_PRV&sign=028e54c4bf40a7197b030872ae4d7c63&t=68db54f9",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/spectrum/1040g34o31mrmmed64s105nic17kg89va0ptka2g?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=028e54c4bf40a7197b030872ae4d7c63&t=68db54f9",
                                "width": 720
                            }
                        ],
                        "interaction_area": {
                            "status": false,
                            "text": "0",
                            "type": 1
                        },
                        "last_update_time": 0,
                        "liked": false,
                        "liked_count": 0,
                        "nice_count": 0,
                        "niced": false,
                        "note_attributes": [],
                        "result_from": "",
                        "shared_count": 0,
                        "tag_info": {
                            "title": "",
                            "type": ""
                        },
                        "timestamp": 1758790077,
                        "title": "旧文几分钟生成视频",
                        "type": "video",
                        "update_time": 1758790196000,
                        "user": {
                            "followed": false,
                            "images": "https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31ms9tc9l4u005nic17kg89vair8g6og?imageView2/2/w/80/format/jpg",
                            "nickname": "AI科技观察员",
                            "red_id": "790488722",
                            "red_official_verified": false,
                            "red_official_verify_type": 0,
                            "show_red_official_verify_icon": false,
                            "track_duration": 0,
                            "userid": "5e4c09e900000000010027ea"
                        },
                        "video_info_v2": {
                            "capa": {
                                "duration": 64,
                                "frame_ts": 0,
                                "is_upload": false,
                                "is_user_select": false
                            },
                            "consumer": {
                                "can_super_resolution": false
                            },
                            "image": {
                                "thumbnail": "http://sns-na-i1.xhscdn.com/frame/110/0/01e8d501b538829600100000000199800ef4b2_0.webp?imageView2/2/w/5000/h/5000/format/webp/q/90&ap=5&sc=SRH_ORG&sign=2b40bb98a1dc85417875d063fc5a0c12&t=68db54f9",
                                "thumbnail_dim": "http://sns-na-i1.xhscdn.com/frame/110/0/01e8d501b538829600100000000199800ef4b2_0.webp?imageView2/2/w/720/h/720/format/webp&ap=5&sc=SRH_SPRT&sign=2b40bb98a1dc85417875d063fc5a0c12&t=68db54f9"
                            },
                            "media": {
                                "stream": {
                                    "av1": [],
                                    "h264": [
                                        {
                                            "audio_bitrate": 56100,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 64760,
                                            "avg_bitrate": 1348924,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/1/110/258/01e8d501b53882960103700199800f4351_258.mp4"
                                            ],
                                            "default_stream": 0,
                                            "duration": 64766,
                                            "format": "mp4",
                                            "fps": 30,
                                            "hdr_type": 0,
                                            "height": 1280,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/1/110/258/01e8d501b53882960103700199800f4351_258.mp4?sign=21a3caebbf4fa80be85cca72748f86c0&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "0"
                                            },
                                            "psnr": 0,
                                            "quality_type": "HD",
                                            "rotate": 0,
                                            "size": 10920722,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "X264_MP4",
                                            "stream_type": 258,
                                            "video_bitrate": 1286075,
                                            "video_codec": "h264",
                                            "video_duration": 64766,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 59,
                                            "width": 720
                                        }
                                    ],
                                    "h265": [
                                        {
                                            "audio_bitrate": 128229,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 64760,
                                            "avg_bitrate": 748631,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/1/110/114/01e8d501b53882960103700199800fb108_114.mp4"
                                            ],
                                            "default_stream": 1,
                                            "duration": 64766,
                                            "format": "mp4",
                                            "fps": 30,
                                            "hdr_type": 0,
                                            "height": 1280,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/1/110/114/01e8d501b53882960103700199800fb108_114.mp4?sign=7c2a2aa95a8d40470f0dc7aa63f2f503&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "1"
                                            },
                                            "psnr": 43.39099884033203,
                                            "quality_type": "HD",
                                            "rotate": 0,
                                            "size": 6060829,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "R265_MP4_720P_114_android",
                                            "stream_type": 114,
                                            "video_bitrate": 613639,
                                            "video_codec": "hevc",
                                            "video_duration": 64766,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 62,
                                            "width": 720
                                        }
                                    ],
                                    "h266": []
                                },
                                "user_level": 0,
                                "video": {
                                    "biz_id": "281709180157685167",
                                    "biz_name": 110,
                                    "bound": [
                                        {
                                            "h": 0,
                                            "w": 0,
                                            "x": 0,
                                            "y": 0
                                        }
                                    ],
                                    "drm_type": 0,
                                    "duration": 65,
                                    "hdr_type": 0,
                                    "height": 1280,
                                    "md5": "75232b4abc806074b7a8328e025d9a41",
                                    "opaque1": {
                                        "audioClsInfo": "{\"music_ratio\":0.9611786566701176,\"freesound_ratio\":0.0,\"speech_ratio\":0.8712191943994513}",
                                        "audioLevInfo": "{\"audio_quality_level\":\"E\",\"mos_overall\":4.0074,\"version\":\"3.0\"}",
                                        "bottomAvgLuma": "97",
                                        "domestic": "1",
                                        "hasHumanVoice": "true",
                                        "insertSubtitleLanguages": "[\"en-US\"]",
                                        "isSupportSubtitle": "true",
                                        "loudnorm": "{\"lra\":4.8,\"htp\":-3.94,\"hldn\":-20.76,\"ldn\":-18.63,\"thr\":-28.85}",
                                        "rightAvgLuma": "106",
                                        "topAvgLuma": "108",
                                        "videoLanguage": "[\"en-US\"]"
                                    },
                                    "stream_types": [
                                        258,
                                        114
                                    ],
                                    "width": 720
                                },
                                "video_id": 137593991946863250
                            }
                        },
                        "video_preview_type": "full_vertical_screen",
                        "widgets_context": "{\"video\":true,\"origin_video_key\":\"spectrum/1040g0jg31mrmmeph4u005nic17kg89vai6eo57o\",\"flags\":{\"sound_track\":true},\"author_id\":\"5e4c09e900000000010027ea\",\"author_name\":\"AI科技观察员\",\"video_duration\":64}"
                    }
                },
                {
                    "model_type": "note",
                    "note": {
                        "advanced_widgets_groups": {
                            "groups": [
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "note_next_step",
                                        "second_jump_bar",
                                        "note_collection",
                                        "cooperate_binds",
                                        "rec_next_infos",
                                        "video_marks",
                                        "product_review",
                                        "related_search",
                                        "video_goods_cards",
                                        "cooperate_comment_component",
                                        "ads_goods_cards",
                                        "ads_comment_component",
                                        "goods_card_v2",
                                        "video_recommend_tag",
                                        "buyable_goods_card_v2",
                                        "cooperate_search_component",
                                        "ads_engage_bar",
                                        "challenge_card",
                                        "cooperate_engage_bar",
                                        "pgy_comment_component",
                                        "pgy_engage_bar",
                                        "related_recommend",
                                        "next_note_guide",
                                        "widgets_ndb",
                                        "pgy_bbc_exp",
                                        "brand_max_trailer",
                                        "super_activity",
                                        "note_nice_guide",
                                        "pin_search_highlights",
                                        "widgets_enhance",
                                        "packed_goods",
                                        "packed_buyable_goods",
                                        "widgets_ncb",
                                        "note_nice_compound",
                                        "live_shooting_flag",
                                        "widgets_nbb",
                                        "poi_declare",
                                        "async_group"
                                    ],
                                    "mode": 1
                                },
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "vote_stickers",
                                        "bullet_comment_lead",
                                        "note_search_box",
                                        "interact_pk",
                                        "interact_vote",
                                        "guide_heuristic",
                                        "guide_post",
                                        "video_foot_bar",
                                        "follow_guide",
                                        "share_to_msg",
                                        "note_share_prompt_v1",
                                        "note_share_prompt_v2",
                                        "group_share",
                                        "share_guide_bubble",
                                        "goods_enhance_component",
                                        "guide_navigator",
                                        "sync_group"
                                    ],
                                    "mode": 0
                                }
                            ]
                        },
                        "collected": false,
                        "collected_count": 3,
                        "comments_count": 0,
                        "corner_tag_info": [
                            {
                                "icon": "",
                                "location": -1,
                                "style": 0,
                                "text": "RA+En8V0AyThcvuIuHlCqJO/ku9VNTO5qdmBhJWr+WqNqg925WWKVWjyefBoJ5+Y8VNqtgEOESRA5vgldViXZHWUAYWaPk88gD",
                                "text_en": "",
                                "type": "ubt_sig_token"
                            },
                            {
                                "icon": "http://picasso-static.xiaohongshu.com/fe-platform/e9b67af62f67d9d6cfac936f96ad10a85fdb868e.png",
                                "location": 5,
                                "style": 0,
                                "text": "5天前",
                                "text_en": "5 days ago",
                                "type": "publish_time"
                            }
                        ],
                        "cover_image_index": 0,
                        "debug_info_str": "",
                        "desc": "该方案用 Nano Banana、Veo 3 与 N8N 自动化，从一张产品图生成大量保持同一人物形象的UGC视频。流程",
                        "extract_text_enabled": 0,
                        "geo_info": {
                            "distance": ""
                        },
                        "has_music": false,
                        "id": "68d482ea000000000e025991",
                        "images_list": [
                            {
                                "fileid": "spectrum/1040g0k031mr77185ks005nic17kg89vatmpqmq8",
                                "height": 720,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "spectrum/1040g0k031mr77185ks005nic17kg89vatmpqmq8",
                                "url": "http://sns-na-i1.xhscdn.com/spectrum/1040g0k031mr77185ks005nic17kg89vatmpqmq8?imageView2/2/w/576/format/webp/q/88|imageMogr2/strip&redImage/frame/0&ap=5&sc=SRH_PRV&sign=025c4a75a575fbfc62d4aab81e5b56ac&t=68db54f9",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/spectrum/1040g0k031mr77185ks005nic17kg89vatmpqmq8?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=025c4a75a575fbfc62d4aab81e5b56ac&t=68db54f9",
                                "width": 1280
                            }
                        ],
                        "interaction_area": {
                            "status": false,
                            "text": "3",
                            "type": 1
                        },
                        "last_update_time": 0,
                        "liked": false,
                        "liked_count": 3,
                        "nice_count": 0,
                        "niced": false,
                        "note_attributes": [],
                        "result_from": "",
                        "shared_count": 0,
                        "tag_info": {
                            "title": "",
                            "type": ""
                        },
                        "timestamp": 1758757610,
                        "title": "一张图产出一致UGC视频",
                        "type": "video",
                        "update_time": 1758757656000,
                        "user": {
                            "followed": false,
                            "images": "https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31ms9tc9l4u005nic17kg89vair8g6og?imageView2/2/w/80/format/jpg",
                            "nickname": "AI科技观察员",
                            "red_id": "790488722",
                            "red_official_verified": false,
                            "red_official_verify_type": 0,
                            "show_red_official_verify_icon": false,
                            "track_duration": 0,
                            "userid": "5e4c09e900000000010027ea"
                        },
                        "video_info_v2": {
                            "capa": {
                                "duration": 8,
                                "frame_ts": 0,
                                "is_upload": false,
                                "is_user_select": false
                            },
                            "consumer": {
                                "can_super_resolution": false
                            },
                            "image": {
                                "thumbnail": "http://sns-na-i1.xhscdn.com/frame/110/0/01e8d482de38800b001000000001997e1fceb7_0.webp?imageView2/2/w/5000/h/5000/format/webp/q/90&ap=5&sc=SRH_ORG&sign=e49e7bf56bb55c8dc8697bc7db440a15&t=68db54f9",
                                "thumbnail_dim": "http://sns-na-i1.xhscdn.com/frame/110/0/01e8d482de38800b001000000001997e1fceb7_0.webp?imageView2/2/w/720/h/720/format/webp&ap=5&sc=SRH_SPRT&sign=e49e7bf56bb55c8dc8697bc7db440a15&t=68db54f9"
                            },
                            "media": {
                                "stream": {
                                    "av1": [],
                                    "h264": [
                                        {
                                            "audio_bitrate": 56806,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 8057,
                                            "avg_bitrate": 863439,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/1/110/258/01e8d482de38800b01037001997e1f75ab_258.mp4"
                                            ],
                                            "default_stream": 0,
                                            "duration": 8058,
                                            "format": "mp4",
                                            "fps": 24,
                                            "hdr_type": 0,
                                            "height": 720,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/1/110/258/01e8d482de38800b01037001997e1f75ab_258.mp4?sign=7210407e0c048b3f118aea558087d466&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "0"
                                            },
                                            "psnr": 0,
                                            "quality_type": "HD",
                                            "rotate": 0,
                                            "size": 869699,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "X264_MP4",
                                            "stream_type": 258,
                                            "video_bitrate": 805582,
                                            "video_codec": "h264",
                                            "video_duration": 8000,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 59,
                                            "width": 1280
                                        }
                                    ],
                                    "h265": [
                                        {
                                            "audio_bitrate": 129844,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 8057,
                                            "avg_bitrate": 591424,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/1/110/114/01e8d482de38800b01037001997e1f8cc5_114.mp4"
                                            ],
                                            "default_stream": 1,
                                            "duration": 8058,
                                            "format": "mp4",
                                            "fps": 24,
                                            "hdr_type": 0,
                                            "height": 720,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/1/110/114/01e8d482de38800b01037001997e1f8cc5_114.mp4?sign=66d37ae6ce014b4bcdb1bf64bff4827f&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "1"
                                            },
                                            "psnr": 43.540000915527344,
                                            "quality_type": "HD",
                                            "rotate": 0,
                                            "size": 595712,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "R265_MP4_720P_114_android",
                                            "stream_type": 114,
                                            "video_bitrate": 458429,
                                            "video_codec": "hevc",
                                            "video_duration": 8000,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 62,
                                            "width": 1280
                                        }
                                    ],
                                    "h266": []
                                },
                                "user_level": 0,
                                "video": {
                                    "biz_id": "281708635451185553",
                                    "biz_name": 110,
                                    "bound": [
                                        {
                                            "h": 0,
                                            "w": 0,
                                            "x": 0,
                                            "y": 0
                                        }
                                    ],
                                    "drm_type": 0,
                                    "duration": 9,
                                    "hdr_type": 0,
                                    "height": 720,
                                    "md5": "1d722a3cd111ec1475de36630c4b4498",
                                    "opaque1": {
                                        "audioClsInfo": "{\"music_ratio\":0.0,\"freesound_ratio\":0.0,\"speech_ratio\":0.9773012638964359}",
                                        "audioLevInfo": "{\"audio_quality_level\":\"E\",\"mos_overall\":4.0354,\"version\":\"3.0\"}",
                                        "bottomAvgLuma": "143",
                                        "domestic": "1",
                                        "hasHumanVoice": "true",
                                        "isSupportSubtitle": "true",
                                        "loudnorm": "{\"lra\":2.3,\"htp\":-2.77,\"hldn\":-12.65,\"ldn\":-12.65,\"thr\":-22.98}",
                                        "rightAvgLuma": "97",
                                        "topAvgLuma": "121",
                                        "videoLanguage": "[\"en-US\"]"
                                    },
                                    "stream_types": [
                                        258,
                                        114
                                    ],
                                    "width": 1280
                                },
                                "video_id": 137593447173881870
                            }
                        },
                        "widgets_context": "{\"video\":true,\"origin_video_key\":\"spectrum/1040g0jg31mr771hul2005nic17kg89vaqibrh8g\",\"flags\":{\"sound_track\":true},\"author_id\":\"5e4c09e900000000010027ea\",\"author_name\":\"AI科技观察员\",\"video_duration\":8}"
                    }
                },
                {
                    "model_type": "note",
                    "note": {
                        "advanced_widgets_groups": {
                            "groups": [
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "note_next_step",
                                        "second_jump_bar",
                                        "note_collection",
                                        "cooperate_binds",
                                        "rec_next_infos",
                                        "video_marks",
                                        "product_review",
                                        "related_search",
                                        "video_goods_cards",
                                        "cooperate_comment_component",
                                        "ads_goods_cards",
                                        "ads_comment_component",
                                        "goods_card_v2",
                                        "video_recommend_tag",
                                        "buyable_goods_card_v2",
                                        "cooperate_search_component",
                                        "ads_engage_bar",
                                        "challenge_card",
                                        "cooperate_engage_bar",
                                        "pgy_comment_component",
                                        "pgy_engage_bar",
                                        "related_recommend",
                                        "next_note_guide",
                                        "widgets_ndb",
                                        "pgy_bbc_exp",
                                        "brand_max_trailer",
                                        "super_activity",
                                        "note_nice_guide",
                                        "pin_search_highlights",
                                        "widgets_enhance",
                                        "packed_goods",
                                        "packed_buyable_goods",
                                        "widgets_ncb",
                                        "note_nice_compound",
                                        "live_shooting_flag",
                                        "widgets_nbb",
                                        "poi_declare",
                                        "async_group"
                                    ],
                                    "mode": 1
                                },
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "vote_stickers",
                                        "bullet_comment_lead",
                                        "note_search_box",
                                        "interact_pk",
                                        "interact_vote",
                                        "guide_heuristic",
                                        "guide_post",
                                        "video_foot_bar",
                                        "follow_guide",
                                        "share_to_msg",
                                        "note_share_prompt_v1",
                                        "note_share_prompt_v2",
                                        "group_share",
                                        "share_guide_bubble",
                                        "goods_enhance_component",
                                        "guide_navigator",
                                        "sync_group"
                                    ],
                                    "mode": 0
                                }
                            ]
                        },
                        "collected": false,
                        "collected_count": 3,
                        "comments_count": 1,
                        "corner_tag_info": [
                            {
                                "icon": "",
                                "location": -1,
                                "style": 0,
                                "text": "RAqT6ditaAbipeirJuk4ENNod+haXmTw72gHi0vAIHC/zr6iEn/9Cvvsd3g3pKJ+ryiTkm0IyypsgOnBCS0bEaIhQLv34f3zuk",
                                "text_en": "",
                                "type": "ubt_sig_token"
                            },
                            {
                                "icon": "http://picasso-static.xiaohongshu.com/fe-platform/e9b67af62f67d9d6cfac936f96ad10a85fdb868e.png",
                                "location": 5,
                                "style": 0,
                                "text": "6天前",
                                "text_en": "6 days ago",
                                "type": "publish_time"
                            }
                        ],
                        "cover_image_index": 0,
                        "debug_info_str": "",
                        "desc": "Chrome 宣布推出 DevTools MCP 公测版，将 DevTools 能力接入 AI 编码代理。AI 代理可直",
                        "extract_text_enabled": 0,
                        "geo_info": {
                            "distance": ""
                        },
                        "has_music": false,
                        "id": "68d31568000000000e020176",
                        "images_list": [
                            {
                                "fileid": "spectrum/1040g0k031mpqj91q50005nic17kg89va6rapdf0",
                                "height": 1080,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "spectrum/1040g0k031mpqj91q50005nic17kg89va6rapdf0",
                                "url": "http://sns-na-i1.xhscdn.com/spectrum/1040g0k031mpqj91q50005nic17kg89va6rapdf0?imageView2/2/w/576/format/webp/q/88|imageMogr2/strip&redImage/frame/0&ap=5&sc=SRH_PRV&sign=08f149c036c66d7b385779106d639e17&t=68db54f9",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/spectrum/1040g0k031mpqj91q50005nic17kg89va6rapdf0?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=08f149c036c66d7b385779106d639e17&t=68db54f9",
                                "width": 1920
                            }
                        ],
                        "interaction_area": {
                            "status": false,
                            "text": "3",
                            "type": 1
                        },
                        "last_update_time": 0,
                        "liked": false,
                        "liked_count": 3,
                        "nice_count": 0,
                        "niced": false,
                        "note_attributes": [],
                        "result_from": "",
                        "shared_count": 0,
                        "tag_info": {
                            "title": "",
                            "type": ""
                        },
                        "timestamp": 1758664040,
                        "title": "DevTools MCP 公测，AI代理全功能调试",
                        "type": "video",
                        "update_time": 1758665278000,
                        "user": {
                            "followed": false,
                            "images": "https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31ms9tc9l4u005nic17kg89vair8g6og?imageView2/2/w/80/format/jpg",
                            "nickname": "AI科技观察员",
                            "red_id": "790488722",
                            "red_official_verified": false,
                            "red_official_verify_type": 0,
                            "show_red_official_verify_icon": false,
                            "track_duration": 0,
                            "userid": "5e4c09e900000000010027ea"
                        },
                        "video_info_v2": {
                            "capa": {
                                "duration": 32,
                                "frame_ts": 0,
                                "is_upload": false,
                                "is_user_select": false
                            },
                            "consumer": {
                                "can_super_resolution": false
                            },
                            "image": {
                                "thumbnail": "http://sns-na-i1.xhscdn.com/frame/110/0/01e8d3155f38a56f00100000000199788bac98_0.webp?imageView2/2/w/5000/h/5000/format/webp/q/90&ap=5&sc=SRH_ORG&sign=5cb804187fe9f66c8311212180ed0126&t=68db54f9",
                                "thumbnail_dim": "http://sns-na-i1.xhscdn.com/frame/110/0/01e8d3155f38a56f00100000000199788bac98_0.webp?imageView2/2/w/720/h/720/format/webp&ap=5&sc=SRH_SPRT&sign=5cb804187fe9f66c8311212180ed0126&t=68db54f9"
                            },
                            "media": {
                                "stream": {
                                    "av1": [],
                                    "h264": [
                                        {
                                            "audio_bitrate": 0,
                                            "audio_channels": 0,
                                            "audio_duration": 0,
                                            "avg_bitrate": 608431,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/1/110/258/01e8d3155f38a56f0103700199788bc53c_258.mp4"
                                            ],
                                            "default_stream": 0,
                                            "duration": 32534,
                                            "format": "mp4",
                                            "fps": 30,
                                            "hdr_type": 0,
                                            "height": 720,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/1/110/258/01e8d3155f38a56f0103700199788bc53c_258.mp4?sign=64b45d758f9133e7f5f4d19c5808bcdb&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "0"
                                            },
                                            "psnr": 0,
                                            "quality_type": "HD",
                                            "rotate": 0,
                                            "size": 2474339,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "X264_MP4",
                                            "stream_type": 258,
                                            "video_bitrate": 605429,
                                            "video_codec": "h264",
                                            "video_duration": 32533,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 59,
                                            "width": 1280
                                        }
                                    ],
                                    "h265": [
                                        {
                                            "audio_bitrate": 0,
                                            "audio_channels": 0,
                                            "audio_duration": 0,
                                            "avg_bitrate": 546641,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/1/110/114/01e8d3155f38a56f0103700199788c5c1f_114.mp4"
                                            ],
                                            "default_stream": 1,
                                            "duration": 32484,
                                            "format": "mp4",
                                            "fps": 60,
                                            "hdr_type": 0,
                                            "height": 720,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/1/110/114/01e8d3155f38a56f0103700199788c5c1f_114.mp4?sign=386150639945b90374e11d1f3d853afe&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "1"
                                            },
                                            "psnr": 43.84600067138672,
                                            "quality_type": "HD",
                                            "rotate": 0,
                                            "size": 2219638,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "R265_MP4_720P_114_android",
                                            "stream_type": 114,
                                            "video_bitrate": 540624,
                                            "video_codec": "hevc",
                                            "video_duration": 32483,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 62,
                                            "width": 1280
                                        },
                                        {
                                            "audio_bitrate": 0,
                                            "audio_channels": 0,
                                            "audio_duration": 0,
                                            "avg_bitrate": 1026909,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/1/110/115/01e8d3155f38a56f0103700199788c9f93_115.mp4"
                                            ],
                                            "default_stream": 0,
                                            "duration": 32484,
                                            "format": "mp4",
                                            "fps": 60,
                                            "hdr_type": 0,
                                            "height": 1080,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/1/110/115/01e8d3155f38a56f0103700199788c9f93_115.mp4?sign=a644018d0bdc8ee6ff5e314685ac42e8&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "1"
                                            },
                                            "psnr": 44.25899887084961,
                                            "quality_type": "FHD",
                                            "rotate": 0,
                                            "size": 4169765,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "R265_MP4_1080P_115_and",
                                            "stream_type": 115,
                                            "video_bitrate": 1020894,
                                            "video_codec": "hevc",
                                            "video_duration": 32483,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 73,
                                            "width": 1920
                                        }
                                    ],
                                    "h266": []
                                },
                                "user_level": 0,
                                "video": {
                                    "biz_id": "281707065607061878",
                                    "biz_name": 110,
                                    "bound": [
                                        {
                                            "h": 0,
                                            "w": 0,
                                            "x": 0,
                                            "y": 0
                                        }
                                    ],
                                    "drm_type": 0,
                                    "duration": 33,
                                    "hdr_type": 0,
                                    "height": 1080,
                                    "md5": "e8a9b39f4eeaf9c9fbacf9817fa66cf3",
                                    "opaque1": {
                                        "audioClsInfo": "{}",
                                        "audioLevInfo": "{\"version\":\"3.0\"}",
                                        "bottomAvgLuma": "46",
                                        "domestic": "1",
                                        "hasHumanVoice": "false",
                                        "isSupportSubtitle": "false",
                                        "rightAvgLuma": "44",
                                        "topAvgLuma": "56"
                                    },
                                    "stream_types": [
                                        258,
                                        114,
                                        115
                                    ],
                                    "width": 1920
                                },
                                "video_id": 137591877380121970
                            }
                        },
                        "widgets_context": "{\"video\":true,\"origin_video_key\":\"spectrum/1040g0jg31mpqj9bel0005nic17kg89vajrm2ki0\",\"flags\":{\"sound_track\":true},\"author_id\":\"5e4c09e900000000010027ea\",\"author_name\":\"AI科技观察员\",\"video_duration\":32}"
                    }
                },
                {
                    "model_type": "note",
                    "note": {
                        "advanced_widgets_groups": {
                            "groups": [
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "note_next_step",
                                        "second_jump_bar",
                                        "note_collection",
                                        "cooperate_binds",
                                        "rec_next_infos",
                                        "video_marks",
                                        "product_review",
                                        "related_search",
                                        "video_goods_cards",
                                        "cooperate_comment_component",
                                        "ads_goods_cards",
                                        "ads_comment_component",
                                        "goods_card_v2",
                                        "video_recommend_tag",
                                        "buyable_goods_card_v2",
                                        "cooperate_search_component",
                                        "ads_engage_bar",
                                        "challenge_card",
                                        "cooperate_engage_bar",
                                        "pgy_comment_component",
                                        "pgy_engage_bar",
                                        "related_recommend",
                                        "next_note_guide",
                                        "widgets_ndb",
                                        "pgy_bbc_exp",
                                        "brand_max_trailer",
                                        "super_activity",
                                        "note_nice_guide",
                                        "pin_search_highlights",
                                        "widgets_enhance",
                                        "packed_goods",
                                        "packed_buyable_goods",
                                        "widgets_ncb",
                                        "note_nice_compound",
                                        "live_shooting_flag",
                                        "widgets_nbb",
                                        "poi_declare",
                                        "async_group"
                                    ],
                                    "mode": 1
                                },
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "vote_stickers",
                                        "bullet_comment_lead",
                                        "note_search_box",
                                        "interact_pk",
                                        "interact_vote",
                                        "guide_heuristic",
                                        "guide_post",
                                        "video_foot_bar",
                                        "follow_guide",
                                        "share_to_msg",
                                        "note_share_prompt_v1",
                                        "note_share_prompt_v2",
                                        "group_share",
                                        "share_guide_bubble",
                                        "goods_enhance_component",
                                        "guide_navigator",
                                        "sync_group"
                                    ],
                                    "mode": 0
                                }
                            ]
                        },
                        "collected": false,
                        "collected_count": 1,
                        "comments_count": 0,
                        "corner_tag_info": [
                            {
                                "icon": "",
                                "location": -1,
                                "style": 0,
                                "text": "RAMQZmfaN+v3D937lToMSRnVP14v0laa5cD2npaUCoiwgPUgX+78zIpJXGiejdtP/ck55fLrB51ysUfnf3TSJd/dhe1tXGHWL5",
                                "text_en": "",
                                "type": "ubt_sig_token"
                            },
                            {
                                "icon": "http://picasso-static.xiaohongshu.com/fe-platform/e9b67af62f67d9d6cfac936f96ad10a85fdb868e.png",
                                "location": 5,
                                "style": 0,
                                "text": "2天前",
                                "text_en": "2 days ago",
                                "type": "publish_time"
                            }
                        ],
                        "cover_image_index": 0,
                        "debug_info_str": "",
                        "desc": "阿里巴巴在云栖大会（Apsara 2025）发布四款新模型：包括一款参数规模达万亿的语言大模型；一款可从图像生成代码的视",
                        "extract_text_enabled": 0,
                        "geo_info": {
                            "distance": ""
                        },
                        "has_music": false,
                        "id": "68d7965f000000001101ea78",
                        "images_list": [
                            {
                                "fileid": "spectrum/1040g0k031mu7au7u4s005nic17kg89vacetcfo8",
                                "height": 720,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "spectrum/1040g0k031mu7au7u4s005nic17kg89vacetcfo8",
                                "url": "http://sns-na-i1.xhscdn.com/spectrum/1040g0k031mu7au7u4s005nic17kg89vacetcfo8?imageView2/2/w/576/format/webp/q/88|imageMogr2/strip&redImage/frame/0&ap=5&sc=SRH_PRV&sign=ba2bc38092a9c82a9a9cf3ae74458965&t=68db54f9",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/spectrum/1040g0k031mu7au7u4s005nic17kg89vacetcfo8?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=ba2bc38092a9c82a9a9cf3ae74458965&t=68db54f9",
                                "width": 946
                            }
                        ],
                        "interaction_area": {
                            "status": false,
                            "text": "6",
                            "type": 1
                        },
                        "last_update_time": 0,
                        "liked": false,
                        "liked_count": 6,
                        "nice_count": 0,
                        "niced": false,
                        "note_attributes": [],
                        "result_from": "",
                        "shared_count": 1,
                        "tag_info": {
                            "title": "",
                            "type": ""
                        },
                        "timestamp": 1758959199,
                        "title": "阿里发布1万亿LLM等四款AI",
                        "type": "video",
                        "update_time": 1758959249000,
                        "user": {
                            "followed": false,
                            "images": "https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31ms9tc9l4u005nic17kg89vair8g6og?imageView2/2/w/80/format/jpg",
                            "nickname": "AI科技观察员",
                            "red_id": "790488722",
                            "red_official_verified": false,
                            "red_official_verify_type": 0,
                            "show_red_official_verify_icon": false,
                            "track_duration": 0,
                            "userid": "5e4c09e900000000010027ea"
                        },
                        "video_info_v2": {
                            "capa": {
                                "duration": 28,
                                "frame_ts": 0,
                                "is_upload": false,
                                "is_user_select": false
                            },
                            "consumer": {
                                "can_super_resolution": false
                            },
                            "image": {
                                "thumbnail": "http://sns-na-i1.xhscdn.com/frame/110/0/01e8d7964e38b7a2001000000001998a237fa7_0.webp?imageView2/2/w/5000/h/5000/format/webp/q/90&ap=5&sc=SRH_ORG&sign=da9b652731ed39b228945aead866a8c3&t=68db54f9",
                                "thumbnail_dim": "http://sns-na-i1.xhscdn.com/frame/110/0/01e8d7964e38b7a2001000000001998a237fa7_0.webp?imageView2/2/w/720/h/720/format/webp&ap=5&sc=SRH_SPRT&sign=da9b652731ed39b228945aead866a8c3&t=68db54f9"
                            },
                            "media": {
                                "stream": {
                                    "av1": [],
                                    "h264": [
                                        {
                                            "audio_bitrate": 56224,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 28955,
                                            "avg_bitrate": 317570,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/1/110/258/01e8d7964e38b7a201037001998a23810a_258.mp4"
                                            ],
                                            "default_stream": 0,
                                            "duration": 28956,
                                            "format": "mp4",
                                            "fps": 30,
                                            "hdr_type": 0,
                                            "height": 720,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/1/110/258/01e8d7964e38b7a201037001998a23810a_258.mp4?sign=576403c5e9cba2b86b2b66a3068fbc9b&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "0"
                                            },
                                            "psnr": 0,
                                            "quality_type": "HD",
                                            "rotate": 0,
                                            "size": 1149447,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "X264_MP4",
                                            "stream_type": 258,
                                            "video_bitrate": 255215,
                                            "video_codec": "h264",
                                            "video_duration": 28866,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 59,
                                            "width": 946
                                        }
                                    ],
                                    "h265": [
                                        {
                                            "audio_bitrate": 128513,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 28955,
                                            "avg_bitrate": 285435,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/1/110/114/01e8d7964e38b7a201037001998a243220_114.mp4"
                                            ],
                                            "default_stream": 1,
                                            "duration": 28956,
                                            "format": "mp4",
                                            "fps": 50,
                                            "hdr_type": 0,
                                            "height": 720,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/1/110/114/01e8d7964e38b7a201037001998a243220_114.mp4?sign=cfa21c50f107e13c2a6afae953b40cf3&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "1"
                                            },
                                            "psnr": 50.0890007019043,
                                            "quality_type": "HD",
                                            "rotate": 0,
                                            "size": 1033132,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "R265_MP4_720P_114_android",
                                            "stream_type": 114,
                                            "video_bitrate": 148890,
                                            "video_codec": "hevc",
                                            "video_duration": 28840,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 62,
                                            "width": 946
                                        }
                                    ],
                                    "h266": []
                                },
                                "user_level": 0,
                                "video": {
                                    "biz_id": "281712017554139768",
                                    "biz_name": 110,
                                    "bound": [
                                        {
                                            "h": 0,
                                            "w": 0,
                                            "x": 0,
                                            "y": 0
                                        }
                                    ],
                                    "drm_type": 0,
                                    "duration": 29,
                                    "hdr_type": 0,
                                    "height": 720,
                                    "md5": "bec925a7df7b06de22babb278d2e7d41",
                                    "opaque1": {
                                        "audioClsInfo": "{\"music_ratio\":0.9300795801287788,\"freesound_ratio\":0.26445135810137216,\"speech_ratio\":0.0}",
                                        "audioLevInfo": "{\"audio_quality_level\":\"E\",\"mos_overall\":3.8273,\"version\":\"3.0\"}",
                                        "bottomAvgLuma": "53",
                                        "domestic": "1",
                                        "hasHumanVoice": "false",
                                        "isSupportSubtitle": "false",
                                        "loudnorm": "{\"lra\":9.6,\"htp\":-6.85,\"hldn\":-21.75,\"ldn\":-14.56,\"thr\":-24.75}",
                                        "rightAvgLuma": "54",
                                        "topAvgLuma": "54"
                                    },
                                    "stream_types": [
                                        258,
                                        114
                                    ],
                                    "width": 946
                                },
                                "video_id": 137596829192206240
                            }
                        },
                        "widgets_context": "{\"video\":true,\"origin_video_key\":\"spectrum/1040g0jg31mu7auff4s005nic17kg89vav9idmh8\",\"flags\":{\"sound_track\":true},\"author_id\":\"5e4c09e900000000010027ea\",\"author_name\":\"AI科技观察员\",\"video_duration\":28}"
                    }
                },
                {
                    "model_type": "note",
                    "note": {
                        "advanced_widgets_groups": {
                            "groups": [
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "note_next_step",
                                        "second_jump_bar",
                                        "note_collection",
                                        "cooperate_binds",
                                        "rec_next_infos",
                                        "video_marks",
                                        "product_review",
                                        "related_search",
                                        "video_goods_cards",
                                        "cooperate_comment_component",
                                        "ads_goods_cards",
                                        "ads_comment_component",
                                        "goods_card_v2",
                                        "video_recommend_tag",
                                        "buyable_goods_card_v2",
                                        "cooperate_search_component",
                                        "ads_engage_bar",
                                        "challenge_card",
                                        "cooperate_engage_bar",
                                        "pgy_comment_component",
                                        "pgy_engage_bar",
                                        "related_recommend",
                                        "next_note_guide",
                                        "widgets_ndb",
                                        "pgy_bbc_exp",
                                        "brand_max_trailer",
                                        "super_activity",
                                        "note_nice_guide",
                                        "pin_search_highlights",
                                        "widgets_enhance",
                                        "packed_goods",
                                        "packed_buyable_goods",
                                        "widgets_ncb",
                                        "note_nice_compound",
                                        "live_shooting_flag",
                                        "widgets_nbb",
                                        "poi_declare",
                                        "async_group"
                                    ],
                                    "mode": 1
                                },
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "vote_stickers",
                                        "bullet_comment_lead",
                                        "note_search_box",
                                        "interact_pk",
                                        "interact_vote",
                                        "guide_heuristic",
                                        "guide_post",
                                        "video_foot_bar",
                                        "follow_guide",
                                        "share_to_msg",
                                        "note_share_prompt_v1",
                                        "note_share_prompt_v2",
                                        "group_share",
                                        "share_guide_bubble",
                                        "goods_enhance_component",
                                        "guide_navigator",
                                        "sync_group"
                                    ],
                                    "mode": 0
                                }
                            ]
                        },
                        "collected": false,
                        "collected_count": 3,
                        "comments_count": 0,
                        "corner_tag_info": [
                            {
                                "icon": "",
                                "location": -1,
                                "style": 0,
                                "text": "RAkyqFF6i+fAzIG1/bHh7lPpf3wvS7FdvpntAkyLLgCBYRgY2rnMSXo28AcJL0IOtrMJNSwoZnIA9XTK+1zDJdaQT1M5kC/zor",
                                "text_en": "",
                                "type": "ubt_sig_token"
                            },
                            {
                                "icon": "http://picasso-static.xiaohongshu.com/fe-platform/e9b67af62f67d9d6cfac936f96ad10a85fdb868e.png",
                                "location": 5,
                                "style": 0,
                                "text": "09-20",
                                "text_en": "09-20",
                                "type": "publish_time"
                            }
                        ],
                        "cover_image_index": 0,
                        "debug_info_str": "",
                        "desc": "创作者@visualsk2 展示了利用 KLING 2.1 的起止帧功能生成整段画面的流程。每个场景均由起始帧与结束帧驱",
                        "extract_text_enabled": 0,
                        "geo_info": {
                            "distance": ""
                        },
                        "has_music": false,
                        "id": "68cdb331000000000e027138",
                        "images_list": [
                            {
                                "fileid": "spectrum/1040g34o31mkibk584q105nic17kg89vapfpeq0o",
                                "height": 1056,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "spectrum/1040g34o31mkibk584q105nic17kg89vapfpeq0o",
                                "url": "http://sns-na-i1.xhscdn.com/spectrum/1040g34o31mkibk584q105nic17kg89vapfpeq0o?imageView2/2/w/576/format/webp/q/88|imageMogr2/strip&redImage/frame/0&ap=5&sc=SRH_PRV&sign=7cd51ba20200c15e4cebf74941ee380b&t=68db54f9",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/spectrum/1040g34o31mkibk584q105nic17kg89vapfpeq0o?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=7cd51ba20200c15e4cebf74941ee380b&t=68db54f9",
                                "width": 1956
                            }
                        ],
                        "interaction_area": {
                            "status": false,
                            "text": "6",
                            "type": 1
                        },
                        "last_update_time": 0,
                        "liked": false,
                        "liked_count": 6,
                        "nice_count": 0,
                        "niced": false,
                        "note_attributes": [],
                        "result_from": "",
                        "shared_count": 1,
                        "tag_info": {
                            "title": "",
                            "type": ""
                        },
                        "timestamp": 1758311217,
                        "title": "KLING2.1起止帧生成标志性转场",
                        "type": "video",
                        "update_time": 1758311616000,
                        "user": {
                            "followed": false,
                            "images": "https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31ms9tc9l4u005nic17kg89vair8g6og?imageView2/2/w/80/format/jpg",
                            "nickname": "AI科技观察员",
                            "red_id": "790488722",
                            "red_official_verified": false,
                            "red_official_verify_type": 0,
                            "show_red_official_verify_icon": false,
                            "track_duration": 0,
                            "userid": "5e4c09e900000000010027ea"
                        },
                        "video_info_v2": {
                            "capa": {
                                "duration": 58,
                                "frame_ts": 0,
                                "is_upload": false,
                                "is_user_select": false
                            },
                            "consumer": {
                                "can_super_resolution": false
                            },
                            "image": {
                                "thumbnail": "http://sns-na-i1.xhscdn.com/frame/110/0/01e8cdb32d17abd40010000000019963840843_0.webp?imageView2/2/w/5000/h/5000/format/webp/q/90&ap=5&sc=SRH_ORG&sign=b6ede13826cce015a7871034bdd3bbeb&t=68db54f9",
                                "thumbnail_dim": "http://sns-na-i1.xhscdn.com/frame/110/0/01e8cdb32d17abd40010000000019963840843_0.webp?imageView2/2/w/720/h/720/format/webp&ap=5&sc=SRH_SPRT&sign=b6ede13826cce015a7871034bdd3bbeb&t=68db54f9"
                            },
                            "media": {
                                "stream": {
                                    "av1": [],
                                    "h264": [
                                        {
                                            "audio_bitrate": 56155,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 58688,
                                            "avg_bitrate": 2958985,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/79/110/258/01e8cdb32d17abd44f037001996384856c_258.mp4"
                                            ],
                                            "default_stream": 0,
                                            "duration": 58688,
                                            "format": "mp4",
                                            "fps": 24,
                                            "hdr_type": 0,
                                            "height": 720,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/79/110/258/01e8cdb32d17abd44f037001996384856c_258.mp4?sign=f8453772824b09c639683faa76393e56&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "0"
                                            },
                                            "psnr": 0,
                                            "quality_type": "HD",
                                            "rotate": 0,
                                            "size": 21707119,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "X264_MP4",
                                            "stream_type": 258,
                                            "video_bitrate": 2901376,
                                            "video_codec": "h264",
                                            "video_duration": 58625,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 59,
                                            "width": 1334
                                        }
                                    ],
                                    "h265": [
                                        {
                                            "audio_bitrate": 128232,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 58688,
                                            "avg_bitrate": 1101308,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/79/110/114/01e8cdb32d17abd44f037001996384cf4a_114.mp4"
                                            ],
                                            "default_stream": 1,
                                            "duration": 58688,
                                            "format": "mp4",
                                            "fps": 24,
                                            "hdr_type": 0,
                                            "height": 720,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/79/110/114/01e8cdb32d17abd44f037001996384cf4a_114.mp4?sign=1c3bf77095754521de083adac77881e0&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "1"
                                            },
                                            "psnr": 43.49599838256836,
                                            "quality_type": "HD",
                                            "rotate": 0,
                                            "size": 8079198,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "R265_MP4_720P_114_android",
                                            "stream_type": 114,
                                            "video_bitrate": 969228,
                                            "video_codec": "hevc",
                                            "video_duration": 58625,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 62,
                                            "width": 1334
                                        },
                                        {
                                            "audio_bitrate": 128232,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 58688,
                                            "avg_bitrate": 1715709,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/1/110/115/01e8cdb32d17abd401037001996384cb90_115.mp4"
                                            ],
                                            "default_stream": 0,
                                            "duration": 58688,
                                            "format": "mp4",
                                            "fps": 24,
                                            "hdr_type": 0,
                                            "height": 1056,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/1/110/115/01e8cdb32d17abd401037001996384cb90_115.mp4?sign=d9906dc329fcc9b105da96b0189e5378&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "1"
                                            },
                                            "psnr": 44.81999969482422,
                                            "quality_type": "FHD",
                                            "rotate": 0,
                                            "size": 12586442,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "R265_MP4_1080P_115_and",
                                            "stream_type": 115,
                                            "video_bitrate": 1584289,
                                            "video_codec": "hevc",
                                            "video_duration": 58625,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 73,
                                            "width": 1956
                                        }
                                    ],
                                    "h266": []
                                },
                                "user_level": 0,
                                "video": {
                                    "biz_id": "281701146219409720",
                                    "biz_name": 110,
                                    "bound": [
                                        {
                                            "h": 0,
                                            "w": 0,
                                            "x": 0,
                                            "y": 0
                                        }
                                    ],
                                    "drm_type": 0,
                                    "duration": 59,
                                    "hdr_type": 0,
                                    "height": 1056,
                                    "md5": "b994ea42af11fd826d16c7eb8945c968",
                                    "opaque1": {
                                        "audioClsInfo": "{\"music_ratio\":0.8587512647773581,\"freesound_ratio\":0.3181507963467964,\"speech_ratio\":0.0}",
                                        "audioLevInfo": "{\"audio_quality_level\":\"E\",\"mos_overall\":3.8262,\"version\":\"3.0\"}",
                                        "bottomAvgLuma": "76",
                                        "domestic": "1",
                                        "hasHumanVoice": "true",
                                        "isSupportSubtitle": "true",
                                        "loudnorm": "{\"lra\":10.6,\"htp\":0.07,\"hldn\":-13.84,\"ldn\":-10.15,\"thr\":-20.85}",
                                        "rightAvgLuma": "78",
                                        "topAvgLuma": "86",
                                        "videoLanguage": "[\"en-US\"]"
                                    },
                                    "stream_types": [
                                        258,
                                        114,
                                        115
                                    ],
                                    "width": 1956
                                },
                                "video_id": 137585958074166220
                            }
                        },
                        "widgets_context": "{\"video\":true,\"origin_video_key\":\"spectrum/1040g35831mkibkq9l2105nic17kg89vatrrld3g\",\"flags\":{\"sound_track\":true},\"author_id\":\"5e4c09e900000000010027ea\",\"author_name\":\"AI科技观察员\",\"video_duration\":58}"
                    }
                },
                {
                    "model_type": "note",
                    "note": {
                        "advanced_widgets_groups": {
                            "groups": [
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "note_next_step",
                                        "second_jump_bar",
                                        "cooperate_binds",
                                        "note_collection",
                                        "rec_next_infos",
                                        "image_stickers",
                                        "image_filters",
                                        "product_review",
                                        "related_search",
                                        "cooperate_comment_component",
                                        "image_goods_cards",
                                        "ads_goods_cards",
                                        "ads_comment_component",
                                        "goods_card_v2",
                                        "image_template",
                                        "buyable_goods_card_v2",
                                        "ads_engage_bar",
                                        "challenge_card",
                                        "cooperate_engage_bar",
                                        "guide_post",
                                        "pgy_comment_component",
                                        "pgy_engage_bar",
                                        "bar_below_image",
                                        "aigc_collection",
                                        "co_produce",
                                        "widgets_ndb",
                                        "next_note_guide",
                                        "pgy_bbc_exp",
                                        "async_group",
                                        "super_activity",
                                        "widgets_enhance",
                                        "music_player",
                                        "soundtrack_player"
                                    ],
                                    "mode": 1
                                },
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "vote_stickers",
                                        "bullet_comment_lead",
                                        "note_search_box",
                                        "interact_pk",
                                        "interact_vote",
                                        "guide_heuristic",
                                        "share_to_msg",
                                        "follow_guide",
                                        "note_share_prompt_v1",
                                        "sync_group",
                                        "group_share",
                                        "share_guide_bubble",
                                        "widgets_share",
                                        "guide_navigator"
                                    ],
                                    "mode": 0
                                }
                            ]
                        },
                        "collected": false,
                        "collected_count": 0,
                        "comments_count": 1,
                        "corner_tag_info": [
                            {
                                "icon": "",
                                "location": -1,
                                "style": 0,
                                "text": "RA7zNafQK2fdGAmGo5nJW2ok+qFHlvAD1pO6wqTYEa9fRxPQN4UZqoDCZf5Y925uxyLm8JeJpI1efobxGfedIng8s1WLL6/LAz",
                                "text_en": "",
                                "type": "ubt_sig_token"
                            },
                            {
                                "icon": "http://picasso-static.xiaohongshu.com/fe-platform/e9b67af62f67d9d6cfac936f96ad10a85fdb868e.png",
                                "location": 5,
                                "style": 0,
                                "text": "08-12",
                                "text_en": "08-12",
                                "type": "publish_time"
                            }
                        ],
                        "cover_image_index": 0,
                        "debug_info_str": "",
                        "desc": "",
                        "extract_text_enabled": 0,
                        "geo_info": {
                            "distance": ""
                        },
                        "has_music": false,
                        "id": "689b5b58000000001d034755",
                        "images_list": [
                            {
                                "fileid": "notes_pre_post/1040g3k031l3d4ggp32005n5b22p5sbt7odsi19o",
                                "height": 1200,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "notes_pre_post/1040g3k031l3d4ggp32005n5b22p5sbt7odsi19o",
                                "url": "http://sns-na-i1.xhscdn.com/notes_pre_post/1040g3k031l3d4ggp32005n5b22p5sbt7odsi19o?imageView2/2/w/576/format/webp/q/88|imageMogr2/strip&redImage/frame/0&ap=5&sc=SRH_PRV&sign=79dac017bd17e07ac75ff3e54a537f07&t=68db54f9",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/notes_pre_post/1040g3k031l3d4ggp32005n5b22p5sbt7odsi19o?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=79dac017bd17e07ac75ff3e54a537f07&t=68db54f9",
                                "width": 900
                            }
                        ],
                        "interaction_area": {
                            "status": false,
                            "text": "0",
                            "type": 1
                        },
                        "last_update_time": 0,
                        "liked": false,
                        "liked_count": 0,
                        "nice_count": 0,
                        "niced": false,
                        "note_attributes": [],
                        "result_from": "",
                        "shared_count": 0,
                        "tag_info": {
                            "title": "",
                            "type": ""
                        },
                        "timestamp": 1755011928,
                        "title": "📣我的笔记阅读量破1万❗️️",
                        "type": "normal",
                        "update_time": 1755011967000,
                        "user": {
                            "followed": false,
                            "images": "https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31hrsptb3js0g5n5b22p5sbt7u80vhk0?imageView2/2/w/80/format/jpg",
                            "nickname": "momobo 💤",
                            "red_id": "976524145",
                            "red_official_verified": false,
                            "red_official_verify_type": 0,
                            "show_red_official_verify_icon": false,
                            "track_duration": 0,
                            "userid": "5cab10b20000000017022fa7"
                        },
                        "widgets_context": "{\"flags\":{},\"author_id\":\"5cab10b20000000017022fa7\",\"author_name\":\"momobo 💤\"}"
                    }
                },
                {
                    "model_type": "note",
                    "note": {
                        "advanced_widgets_groups": {
                            "groups": [
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "note_next_step",
                                        "second_jump_bar",
                                        "note_collection",
                                        "cooperate_binds",
                                        "rec_next_infos",
                                        "video_marks",
                                        "product_review",
                                        "related_search",
                                        "video_goods_cards",
                                        "cooperate_comment_component",
                                        "ads_goods_cards",
                                        "ads_comment_component",
                                        "goods_card_v2",
                                        "video_recommend_tag",
                                        "buyable_goods_card_v2",
                                        "cooperate_search_component",
                                        "ads_engage_bar",
                                        "challenge_card",
                                        "cooperate_engage_bar",
                                        "pgy_comment_component",
                                        "pgy_engage_bar",
                                        "related_recommend",
                                        "next_note_guide",
                                        "widgets_ndb",
                                        "pgy_bbc_exp",
                                        "brand_max_trailer",
                                        "super_activity",
                                        "note_nice_guide",
                                        "pin_search_highlights",
                                        "widgets_enhance",
                                        "packed_goods",
                                        "packed_buyable_goods",
                                        "widgets_ncb",
                                        "note_nice_compound",
                                        "live_shooting_flag",
                                        "widgets_nbb",
                                        "poi_declare",
                                        "async_group"
                                    ],
                                    "mode": 1
                                },
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "vote_stickers",
                                        "bullet_comment_lead",
                                        "note_search_box",
                                        "interact_pk",
                                        "interact_vote",
                                        "guide_heuristic",
                                        "guide_post",
                                        "video_foot_bar",
                                        "follow_guide",
                                        "share_to_msg",
                                        "note_share_prompt_v1",
                                        "note_share_prompt_v2",
                                        "group_share",
                                        "share_guide_bubble",
                                        "goods_enhance_component",
                                        "guide_navigator",
                                        "sync_group"
                                    ],
                                    "mode": 0
                                }
                            ]
                        },
                        "collected": false,
                        "collected_count": 10,
                        "comments_count": 0,
                        "corner_tag_info": [
                            {
                                "icon": "",
                                "location": -1,
                                "style": 0,
                                "text": "RAV9flReGBJS1iJbFKdIVMRrxYqDMOrHgUS+xeAilOJ30WC+H6kHVK0nqq5IgEVnnGEuttsAsMhsdMDduznI8YgdiGmwyY4RjX",
                                "text_en": "",
                                "type": "ubt_sig_token"
                            },
                            {
                                "icon": "http://picasso-static.xiaohongshu.com/fe-platform/e9b67af62f67d9d6cfac936f96ad10a85fdb868e.png",
                                "location": 5,
                                "style": 0,
                                "text": "09-17",
                                "text_en": "09-17",
                                "type": "publish_time"
                            }
                        ],
                        "cover_image_index": 0,
                        "debug_info_str": "",
                        "desc": "该方案基于 n8n，结合 Airtable、Apify 与 Gemini，实现对 Instagram 视频的自动化抓取与",
                        "extract_text_enabled": 0,
                        "geo_info": {
                            "distance": ""
                        },
                        "has_music": false,
                        "id": "68cad802000000000b013d31",
                        "images_list": [
                            {
                                "fileid": "spectrum/1040g34o31mhp3e9lku105nic17kg89vad18bf0g",
                                "height": 1080,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "spectrum/1040g34o31mhp3e9lku105nic17kg89vad18bf0g",
                                "url": "http://sns-na-i1.xhscdn.com/spectrum/1040g34o31mhp3e9lku105nic17kg89vad18bf0g?imageView2/2/w/576/format/webp/q/88|imageMogr2/strip&redImage/frame/0&ap=5&sc=SRH_PRV&sign=bb6e50c433e119b2f9f0d9c9261abd54&t=68db54f9",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/spectrum/1040g34o31mhp3e9lku105nic17kg89vad18bf0g?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=bb6e50c433e119b2f9f0d9c9261abd54&t=68db54f9",
                                "width": 1914
                            }
                        ],
                        "interaction_area": {
                            "status": false,
                            "text": "10",
                            "type": 1
                        },
                        "last_update_time": 0,
                        "liked": false,
                        "liked_count": 10,
                        "nice_count": 0,
                        "niced": false,
                        "note_attributes": [],
                        "result_from": "",
                        "shared_count": 1,
                        "tag_info": {
                            "title": "",
                            "type": ""
                        },
                        "timestamp": 1758124034,
                        "title": "n8n全自动抓取分析IG视频",
                        "type": "video",
                        "update_time": 1758125279000,
                        "user": {
                            "followed": false,
                            "images": "https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31ms9tc9l4u005nic17kg89vair8g6og?imageView2/2/w/80/format/jpg",
                            "nickname": "AI科技观察员",
                            "red_id": "790488722",
                            "red_official_verified": false,
                            "red_official_verify_type": 0,
                            "show_red_official_verify_icon": false,
                            "track_duration": 0,
                            "userid": "5e4c09e900000000010027ea"
                        },
                        "video_info_v2": {
                            "capa": {
                                "duration": 16,
                                "frame_ts": 0,
                                "is_upload": false,
                                "is_user_select": false
                            },
                            "consumer": {
                                "can_super_resolution": false
                            },
                            "image": {
                                "thumbnail": "http://sns-na-i1.xhscdn.com/frame/110/0/01e8cad7f717a66f00100000000199585bd622_0.webp?imageView2/2/w/5000/h/5000/format/webp/q/90&ap=5&sc=SRH_ORG&sign=572fcb9c5bb0c45abc7a2e1c4d074e9c&t=68db54f9",
                                "thumbnail_dim": "http://sns-na-i1.xhscdn.com/frame/110/0/01e8cad7f717a66f00100000000199585bd622_0.webp?imageView2/2/w/720/h/720/format/webp&ap=5&sc=SRH_SPRT&sign=572fcb9c5bb0c45abc7a2e1c4d074e9c&t=68db54f9"
                            },
                            "media": {
                                "stream": {
                                    "av1": [],
                                    "h264": [
                                        {
                                            "audio_bitrate": 56390,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 16648,
                                            "avg_bitrate": 666127,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/79/110/258/01e8cad7f717a66f4f03700199585be128_258.mp4"
                                            ],
                                            "default_stream": 0,
                                            "duration": 16649,
                                            "format": "mp4",
                                            "fps": 30,
                                            "hdr_type": 0,
                                            "height": 720,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/79/110/258/01e8cad7f717a66f4f03700199585be128_258.mp4?sign=d49914ce6118429c58d272b0c61995a8&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "0"
                                            },
                                            "psnr": 0,
                                            "quality_type": "HD",
                                            "rotate": 0,
                                            "size": 1386294,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "X264_MP4",
                                            "stream_type": 258,
                                            "token": "",
                                            "video_bitrate": 607807,
                                            "video_codec": "h264",
                                            "video_duration": 16500,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 59,
                                            "width": 1276
                                        }
                                    ],
                                    "h265": [
                                        {
                                            "audio_bitrate": 128892,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 16648,
                                            "avg_bitrate": 446902,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/79/110/114/01e8cad7f717a66f4f03700199585c07f4_114.mp4"
                                            ],
                                            "default_stream": 1,
                                            "duration": 16649,
                                            "format": "mp4",
                                            "fps": 30,
                                            "hdr_type": 0,
                                            "height": 720,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/79/110/114/01e8cad7f717a66f4f03700199585c07f4_114.mp4?sign=19c45faaea022420854c2775391cdf10&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "1"
                                            },
                                            "psnr": 47.06399917602539,
                                            "quality_type": "HD",
                                            "rotate": 0,
                                            "size": 930060,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "R265_MP4_720P_114_android",
                                            "stream_type": 114,
                                            "token": "",
                                            "video_bitrate": 313504,
                                            "video_codec": "hevc",
                                            "video_duration": 16500,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 62,
                                            "width": 1276
                                        },
                                        {
                                            "audio_bitrate": 128892,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 16648,
                                            "avg_bitrate": 675756,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/1/110/115/01e8cad7f717a66f0103700199585c812d_115.mp4"
                                            ],
                                            "default_stream": 0,
                                            "duration": 16649,
                                            "format": "mp4",
                                            "fps": 30,
                                            "hdr_type": 0,
                                            "height": 1080,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/1/110/115/01e8cad7f717a66f0103700199585c812d_115.mp4?sign=3b5b51ea17dbbb17f4a4694f85622dd9&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "1"
                                            },
                                            "psnr": 48.064998626708984,
                                            "quality_type": "FHD",
                                            "rotate": 0,
                                            "size": 1406333,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "R265_MP4_1080P_115_and",
                                            "stream_type": 115,
                                            "token": "",
                                            "video_bitrate": 544423,
                                            "video_codec": "hevc",
                                            "video_duration": 16500,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 73,
                                            "width": 1914
                                        }
                                    ],
                                    "h266": []
                                },
                                "user_level": 0,
                                "video": {
                                    "biz_id": "281698005808921905",
                                    "biz_name": 110,
                                    "bound": [
                                        {
                                            "h": 0,
                                            "w": 0,
                                            "x": 0,
                                            "y": 0
                                        }
                                    ],
                                    "drm_type": 0,
                                    "duration": 17,
                                    "hdr_type": 0,
                                    "height": 1080,
                                    "md5": "c0b957e46e86833c42d5ef81d7cf01f8",
                                    "opaque1": {
                                        "audioClsInfo": "{\"music_ratio\":0.0,\"freesound_ratio\":0.0,\"speech_ratio\":0.0}",
                                        "audioLevInfo": "{\"version\":\"3.0\"}",
                                        "bottomAvgLuma": "111",
                                        "domestic": "1",
                                        "hasHumanVoice": "false",
                                        "isSupportSubtitle": "false",
                                        "loudnorm": "{\"lra\":0.0,\"htp\":-120.0,\"hldn\":-120.0,\"ldn\":-120.0,\"thr\":-70.0}",
                                        "rightAvgLuma": "119",
                                        "topAvgLuma": "139"
                                    },
                                    "stream_types": [
                                        258,
                                        114,
                                        115
                                    ],
                                    "width": 1914
                                },
                                "video_id": 137582817547101810
                            }
                        },
                        "widgets_context": "{\"video\":true,\"origin_video_key\":\"spectrum/1040g35831mhp3ejk4u105nic17kg89var1nobag\",\"flags\":{\"sound_track\":true},\"author_id\":\"5e4c09e900000000010027ea\",\"author_name\":\"AI科技观察员\",\"video_duration\":16}"
                    }
                },
                {
                    "model_type": "note",
                    "note": {
                        "advanced_widgets_groups": {
                            "groups": [
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "note_next_step",
                                        "second_jump_bar",
                                        "cooperate_binds",
                                        "note_collection",
                                        "rec_next_infos",
                                        "image_stickers",
                                        "image_filters",
                                        "product_review",
                                        "related_search",
                                        "cooperate_comment_component",
                                        "image_goods_cards",
                                        "ads_goods_cards",
                                        "ads_comment_component",
                                        "goods_card_v2",
                                        "image_template",
                                        "buyable_goods_card_v2",
                                        "ads_engage_bar",
                                        "challenge_card",
                                        "cooperate_engage_bar",
                                        "guide_post",
                                        "pgy_comment_component",
                                        "pgy_engage_bar",
                                        "bar_below_image",
                                        "aigc_collection",
                                        "co_produce",
                                        "widgets_ndb",
                                        "next_note_guide",
                                        "pgy_bbc_exp",
                                        "async_group",
                                        "super_activity",
                                        "widgets_enhance",
                                        "music_player",
                                        "soundtrack_player"
                                    ],
                                    "mode": 1
                                },
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "vote_stickers",
                                        "bullet_comment_lead",
                                        "note_search_box",
                                        "interact_pk",
                                        "interact_vote",
                                        "guide_heuristic",
                                        "share_to_msg",
                                        "follow_guide",
                                        "note_share_prompt_v1",
                                        "sync_group",
                                        "group_share",
                                        "share_guide_bubble",
                                        "widgets_share",
                                        "guide_navigator"
                                    ],
                                    "mode": 0
                                }
                            ]
                        },
                        "collected": false,
                        "collected_count": 1,
                        "comments_count": 2,
                        "corner_tag_info": [
                            {
                                "icon": "",
                                "location": -1,
                                "style": 0,
                                "text": "RA40+KR4fpdjGkJOWZveP4i/R7IoItdnrnRo+Gs1pAiTxJmIYDaXRHaEJ1qNuBQ2/GTy1yRU4TdixZnJfah/Eao8+jxgQq8Cel",
                                "text_en": "",
                                "type": "ubt_sig_token"
                            },
                            {
                                "icon": "http://picasso-static.xiaohongshu.com/fe-platform/e9b67af62f67d9d6cfac936f96ad10a85fdb868e.png",
                                "location": 5,
                                "style": 0,
                                "text": "4天前",
                                "text_en": "4 days ago",
                                "type": "publish_time"
                            }
                        ],
                        "cover_image_index": 0,
                        "debug_info_str": "",
                        "desc": "#晒晒我的小红书头像",
                        "extract_text_enabled": 0,
                        "geo_info": {
                            "distance": ""
                        },
                        "has_music": false,
                        "id": "68d60ccc00000000130190b9",
                        "images_list": [
                            {
                                "fileid": "notes_pre_post/1040g3k831msn9me6lm705o9t8l50kqv2u4j5160",
                                "height": 1080,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "notes_pre_post/1040g3k831msn9me6lm705o9t8l50kqv2u4j5160",
                                "url": "http://sns-na-i1.xhscdn.com/notes_pre_post/1040g3k831msn9me6lm705o9t8l50kqv2u4j5160?imageView2/2/w/576/format/webp/q/88|imageMogr2/strip&redImage/frame/0&ap=5&sc=SRH_PRV&sign=f74d9376add4fc477e62215ac66fed5e&t=68db54f9",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/notes_pre_post/1040g3k831msn9me6lm705o9t8l50kqv2u4j5160?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=f74d9376add4fc477e62215ac66fed5e&t=68db54f9",
                                "width": 1080
                            }
                        ],
                        "interaction_area": {
                            "status": false,
                            "text": "6",
                            "type": 1
                        },
                        "last_update_time": 0,
                        "liked": false,
                        "liked_count": 6,
                        "nice_count": 0,
                        "niced": false,
                        "note_attributes": [],
                        "result_from": "",
                        "shared_count": 0,
                        "tag_info": {
                            "title": "",
                            "type": ""
                        },
                        "timestamp": 1758858444,
                        "title": "康康我的小红书新头像",
                        "type": "normal",
                        "update_time": 1758858483000,
                        "user": {
                            "followed": false,
                            "images": "https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31msn9iotmgl05o9t8l50kqv2ga7c500?imageView2/2/w/80/format/jpg",
                            "nickname": "圆圆",
                            "red_id": "2778223299",
                            "red_official_verified": false,
                            "red_official_verify_type": 0,
                            "show_red_official_verify_icon": false,
                            "track_duration": 0,
                            "userid": "613d454a0000000002026be2"
                        },
                        "widgets_context": "{\"flags\":{},\"author_id\":\"613d454a0000000002026be2\",\"author_name\":\"圆圆\"}"
                    }
                },
                {
                    "model_type": "note",
                    "note": {
                        "advanced_widgets_groups": {
                            "groups": [
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "note_next_step",
                                        "second_jump_bar",
                                        "note_collection",
                                        "cooperate_binds",
                                        "rec_next_infos",
                                        "video_marks",
                                        "product_review",
                                        "related_search",
                                        "video_goods_cards",
                                        "cooperate_comment_component",
                                        "ads_goods_cards",
                                        "ads_comment_component",
                                        "goods_card_v2",
                                        "video_recommend_tag",
                                        "buyable_goods_card_v2",
                                        "cooperate_search_component",
                                        "ads_engage_bar",
                                        "challenge_card",
                                        "cooperate_engage_bar",
                                        "pgy_comment_component",
                                        "pgy_engage_bar",
                                        "related_recommend",
                                        "next_note_guide",
                                        "widgets_ndb",
                                        "pgy_bbc_exp",
                                        "brand_max_trailer",
                                        "super_activity",
                                        "note_nice_guide",
                                        "pin_search_highlights",
                                        "widgets_enhance",
                                        "packed_goods",
                                        "packed_buyable_goods",
                                        "widgets_ncb",
                                        "note_nice_compound",
                                        "live_shooting_flag",
                                        "widgets_nbb",
                                        "poi_declare",
                                        "async_group"
                                    ],
                                    "mode": 1
                                },
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "vote_stickers",
                                        "bullet_comment_lead",
                                        "note_search_box",
                                        "interact_pk",
                                        "interact_vote",
                                        "guide_heuristic",
                                        "guide_post",
                                        "video_foot_bar",
                                        "follow_guide",
                                        "share_to_msg",
                                        "note_share_prompt_v1",
                                        "note_share_prompt_v2",
                                        "group_share",
                                        "share_guide_bubble",
                                        "goods_enhance_component",
                                        "guide_navigator",
                                        "sync_group"
                                    ],
                                    "mode": 0
                                }
                            ]
                        },
                        "collected": false,
                        "collected_count": 106,
                        "comments_count": 18,
                        "corner_tag_info": [
                            {
                                "icon": "",
                                "location": -1,
                                "style": 0,
                                "text": "RAkAMhxfPZd9cKbee0Tib3Y2a8Ux2qdPsdvyO9FlDmIRueKDMXldK15W+minn/r+j9kKfEVWfjMT7q6iMSfTaMrf7HQgIwIw3n",
                                "text_en": "",
                                "type": "ubt_sig_token"
                            },
                            {
                                "icon": "http://picasso-static.xiaohongshu.com/fe-platform/e9b67af62f67d9d6cfac936f96ad10a85fdb868e.png",
                                "location": 5,
                                "style": 0,
                                "text": "昨天 20:35",
                                "text_en": "Yesterday 20:35",
                                "type": "publish_time"
                            }
                        ],
                        "cover_image_index": 0,
                        "debug_info_str": "",
                        "desc": "分享四套年轻又时髦的高智感针织穿搭~ 秋冬和针织真的是绝配！ 美利奴高智POLO衫478333暗夜黑#09 美利奴经典半",
                        "extract_text_enabled": 0,
                        "geo_info": {
                            "distance": ""
                        },
                        "has_music": false,
                        "id": "68da78f2000000000702b682",
                        "images_list": [
                            {
                                "fileid": "1040g00831n10s3b9lm005n5ggqhkjffcag3igp8",
                                "height": 1402,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "1040g00831n10s3b9lm005n5ggqhkjffcag3igp8",
                                "url": "http://sns-na-i1.xhscdn.com/1040g00831n10s3b9lm005n5ggqhkjffcag3igp8?imageView2/2/w/576/format/webp/q/88|imageMogr2/strip&redImage/frame/0&ap=5&sc=SRH_PRV&sign=e117a9ad81b209cb04eb516ed1ef9ad9&t=68db54f9",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/1040g00831n10s3b9lm005n5ggqhkjffcag3igp8?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=e117a9ad81b209cb04eb516ed1ef9ad9&t=68db54f9",
                                "width": 1051
                            }
                        ],
                        "interaction_area": {
                            "status": false,
                            "text": "289",
                            "type": 1
                        },
                        "last_update_time": 0,
                        "liked": false,
                        "liked_count": 289,
                        "nice_count": 0,
                        "niced": false,
                        "note_attributes": [],
                        "result_from": "",
                        "shared_count": 9,
                        "tag_info": {
                            "title": "",
                            "type": ""
                        },
                        "timestamp": 1759149328,
                        "title": "一键入秋🍂初秋跟高智感穿搭超配",
                        "type": "video",
                        "update_time": 1759149328000,
                        "user": {
                            "followed": false,
                            "images": "https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo30qsp55v70s005n5ggqhkjffc58l88mo?imageView2/2/w/80/format/jpg",
                            "nickname": "艺只喵喵",
                            "red_id": "439931902",
                            "red_official_verified": false,
                            "red_official_verify_type": 0,
                            "show_red_official_verify_icon": false,
                            "track_duration": 0,
                            "userid": "5cb086a3000000001201bdec"
                        },
                        "video_info_v2": {
                            "capa": {
                                "duration": 84,
                                "frame_ts": 0,
                                "is_upload": false,
                                "is_user_select": false
                            },
                            "consumer": {
                                "can_super_resolution": false
                            },
                            "image": {
                                "first_frame": "http://sns-na-i1.xhscdn.com/110/0/01e8da78f1e8b87200100000000199956878d0_0.jpg?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=757df4f89a768ad1d4fb2189dcc4f3ae&t=68db54f9",
                                "thumbnail": "http://sns-na-i1.xhscdn.com/frame/110/0/01e8da78f1e8b872001000000001999568abad_0.webp?imageView2/2/w/5000/h/5000/format/webp/q/90&ap=5&sc=SRH_ORG&sign=511c9faea7af172aa8ce4c95cc29e422&t=68db54f9",
                                "thumbnail_dim": "http://sns-na-i1.xhscdn.com/frame/110/0/01e8da78f1e8b872001000000001999568abad_0.webp?imageView2/2/w/720/h/720/format/webp&ap=5&sc=SRH_SPRT&sign=511c9faea7af172aa8ce4c95cc29e422&t=68db54f9"
                            },
                            "media": {
                                "stream": {
                                    "av1": [],
                                    "h264": [
                                        {
                                            "audio_bitrate": 56105,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 84352,
                                            "avg_bitrate": 2488321,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/1/110/258/01e8da78f1e8b87201037001999569768f_258.mp4"
                                            ],
                                            "default_stream": 0,
                                            "duration": 84352,
                                            "format": "mp4",
                                            "fps": 30,
                                            "hdr_type": 0,
                                            "height": 1280,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/1/110/258/01e8da78f1e8b87201037001999569768f_258.mp4?sign=80203eb2c1ddf92fc17a0789c41fc231&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "0"
                                            },
                                            "psnr": 0,
                                            "quality_type": "HD",
                                            "rotate": 0,
                                            "size": 26236864,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "X264_MP4",
                                            "stream_type": 258,
                                            "video_bitrate": 2426203,
                                            "video_codec": "h264",
                                            "video_duration": 84333,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 59,
                                            "width": 720
                                        }
                                    ],
                                    "h265": [
                                        {
                                            "audio_bitrate": 128127,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 84351,
                                            "avg_bitrate": 907111,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/1/110/178/01e8da78f1e8b872010370019995b4af8f_178.mp4"
                                            ],
                                            "default_stream": 1,
                                            "duration": 84352,
                                            "format": "mp4",
                                            "fps": 30,
                                            "hdr_type": 0,
                                            "height": 1280,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/1/110/178/01e8da78f1e8b872010370019995b4af8f_178.mp4?sign=25b97a423053ecfaf211f9f8f30b8fb4&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "1"
                                            },
                                            "psnr": 40.52299880981445,
                                            "quality_type": "HD",
                                            "rotate": 0,
                                            "size": 9564583,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "R265_MP4_720P_178_ANDROID",
                                            "stream_type": 178,
                                            "video_bitrate": 770315,
                                            "video_codec": "hevc",
                                            "video_duration": 84333,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 62,
                                            "width": 720
                                        },
                                        {
                                            "audio_bitrate": 128127,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 84351,
                                            "avg_bitrate": 1299284,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/1/110/179/01e8da78f1e8b872010370019995be157a_179.mp4"
                                            ],
                                            "default_stream": 0,
                                            "duration": 84352,
                                            "format": "mp4",
                                            "fps": 30,
                                            "hdr_type": 0,
                                            "height": 1920,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/1/110/179/01e8da78f1e8b872010370019995be157a_179.mp4?sign=ae55ba8eaf89e49dfcaf8c34f6d082d8&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "1"
                                            },
                                            "psnr": 41.2869987487793,
                                            "quality_type": "FHD",
                                            "rotate": 0,
                                            "size": 13699654,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "R265_MP4_1080P_179_android_mid",
                                            "stream_type": 179,
                                            "video_bitrate": 1162574,
                                            "video_codec": "hevc",
                                            "video_duration": 84333,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 73,
                                            "width": 1080
                                        },
                                        {
                                            "audio_bitrate": 128127,
                                            "audio_channels": 2,
                                            "audio_codec": "aac",
                                            "audio_duration": 84351,
                                            "avg_bitrate": 1713133,
                                            "backup_urls": [
                                                "http://sns-bak-v6.xhscdn.com/stream/1/110/180/01e8da78f1e8b872010370019995ba08da_180.mp4"
                                            ],
                                            "default_stream": 0,
                                            "duration": 84352,
                                            "format": "mp4",
                                            "fps": 30,
                                            "hdr_type": 0,
                                            "height": 1920,
                                            "master_url": "http://sns-video-qc.xhscdn.com/stream/1/110/180/01e8da78f1e8b872010370019995ba08da_180.mp4?sign=dc60af7882393f95efe3aabc6aff7337&t=68dff239",
                                            "opaque1": {
                                                "didLoudnorm": "false",
                                                "pcdn_302_flag": "false",
                                                "pcdn_supplier": "",
                                                "use_pcdn": "1"
                                            },
                                            "psnr": 42.417999267578125,
                                            "quality_type": "FHD",
                                            "rotate": 0,
                                            "size": 18063283,
                                            "sr": 0,
                                            "ssim": 0,
                                            "stream_desc": "R265_MP4_1080P_180_android_high",
                                            "stream_type": 180,
                                            "video_bitrate": 1576515,
                                            "video_codec": "hevc",
                                            "video_duration": 84333,
                                            "vmaf": -1,
                                            "volume": 0,
                                            "weight": 78,
                                            "width": 1080
                                        }
                                    ],
                                    "h266": []
                                },
                                "user_level": 0,
                                "video": {
                                    "biz_id": "281715189703685762",
                                    "biz_name": 110,
                                    "bound": [
                                        {
                                            "h": 0,
                                            "w": 0,
                                            "x": 0,
                                            "y": 0
                                        }
                                    ],
                                    "drm_type": 0,
                                    "duration": 85,
                                    "hdr_type": 0,
                                    "height": 1920,
                                    "md5": "c427711672866b57af6f29a4ac840eda",
                                    "opaque1": {
                                        "audioClsInfo": "{\"music_ratio\":0.99999998814323,\"freesound_ratio\":0.0,\"speech_ratio\":0.04612283559256776}",
                                        "audioLevInfo": "{\"audio_quality_level\":\"E\",\"mos_overall\":4.1783,\"version\":\"3.0\"}",
                                        "bottomAvgLuma": "108",
                                        "domestic": "1",
                                        "hasHumanVoice": "true",
                                        "isSupportSubtitle": "true",
                                        "loudnorm": "{\"lra\":4.6,\"htp\":0.69,\"hldn\":-8.17,\"ldn\":-8.15,\"thr\":-18.23}",
                                        "rightAvgLuma": "109",
                                        "topAvgLuma": "173",
                                        "videoLanguage": "[\"en-US\"]"
                                    },
                                    "stream_types": [
                                        258,
                                        178,
                                        179,
                                        180
                                    ],
                                    "width": 1080
                                },
                                "video_id": 137600001624291440
                            }
                        },
                        "widgets_context": "{\"video\":true,\"origin_video_key\":\"1040g00g31n10s3b6lm005n5ggqhkjffcnt1ld50\",\"flags\":{\"sound_track\":true},\"author_id\":\"5cb086a3000000001201bdec\",\"author_name\":\"艺只喵喵\",\"order_cooperate\":true,\"commercial_bridge_note\":true,\"video_duration\":84}"
                    }
                },
                {
                    "model_type": "note",
                    "note": {
                        "advanced_widgets_groups": {
                            "groups": [
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "note_next_step",
                                        "second_jump_bar",
                                        "cooperate_binds",
                                        "note_collection",
                                        "rec_next_infos",
                                        "image_stickers",
                                        "image_filters",
                                        "product_review",
                                        "related_search",
                                        "cooperate_comment_component",
                                        "image_goods_cards",
                                        "ads_goods_cards",
                                        "ads_comment_component",
                                        "goods_card_v2",
                                        "image_template",
                                        "buyable_goods_card_v2",
                                        "ads_engage_bar",
                                        "challenge_card",
                                        "cooperate_engage_bar",
                                        "guide_post",
                                        "pgy_comment_component",
                                        "pgy_engage_bar",
                                        "bar_below_image",
                                        "aigc_collection",
                                        "co_produce",
                                        "widgets_ndb",
                                        "next_note_guide",
                                        "pgy_bbc_exp",
                                        "async_group",
                                        "super_activity",
                                        "widgets_enhance",
                                        "music_player",
                                        "soundtrack_player"
                                    ],
                                    "mode": 1
                                },
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "vote_stickers",
                                        "bullet_comment_lead",
                                        "note_search_box",
                                        "interact_pk",
                                        "interact_vote",
                                        "guide_heuristic",
                                        "share_to_msg",
                                        "follow_guide",
                                        "note_share_prompt_v1",
                                        "sync_group",
                                        "group_share",
                                        "share_guide_bubble",
                                        "widgets_share",
                                        "guide_navigator"
                                    ],
                                    "mode": 0
                                }
                            ]
                        },
                        "collected": false,
                        "collected_count": 2,
                        "comments_count": 0,
                        "corner_tag_info": [
                            {
                                "icon": "",
                                "location": -1,
                                "style": 0,
                                "text": "RA5MpVb9cCIT2fsXwYnHMPxRgadDCGg+h5o6lUJNX4fp99sfHPqaPYtewn2jGbegSK+69aF5s/JJMwqt9dJTb+y9fZ/UpqLyAW",
                                "text_en": "",
                                "type": "ubt_sig_token"
                            },
                            {
                                "icon": "http://picasso-static.xiaohongshu.com/fe-platform/e9b67af62f67d9d6cfac936f96ad10a85fdb868e.png",
                                "location": 5,
                                "style": 0,
                                "text": "09-15",
                                "text_en": "09-15",
                                "type": "publish_time"
                            }
                        ],
                        "cover_image_index": 0,
                        "debug_info_str": "",
                        "desc": "#增进夫妻感情  #婚姻关系  #夫妻生活变的更幸福  #夫妻共同成长  #拥抱我的身体信号",
                        "extract_text_enabled": 0,
                        "geo_info": {
                            "distance": ""
                        },
                        "has_music": false,
                        "id": "68c7fada000000001d003c3e",
                        "images_list": [
                            {
                                "fileid": "notes_pre_post/1040g3k031meshnuj4u205nic17kg89vae3afpe8",
                                "height": 1248,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "notes_pre_post/1040g3k031meshnuj4u205nic17kg89vae3afpe8",
                                "url": "http://sns-na-i1.xhscdn.com/notes_pre_post/1040g3k031meshnuj4u205nic17kg89vae3afpe8?imageView2/2/w/576/format/webp/q/88|imageMogr2/strip&redImage/frame/0&ap=5&sc=SRH_PRV&sign=74dd7f7f55b4d19bd7aca43af02af2fb&t=68db54f9",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/notes_pre_post/1040g3k031meshnuj4u205nic17kg89vae3afpe8?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=74dd7f7f55b4d19bd7aca43af02af2fb&t=68db54f9",
                                "width": 832
                            },
                            {
                                "fileid": "notes_pre_post/1040g3k031meshnuj4u2g5nic17kg89vab3u6u5o",
                                "height": 1420,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "notes_pre_post/1040g3k031meshnuj4u2g5nic17kg89vab3u6u5o",
                                "url": "",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/notes_pre_post/1040g3k031meshnuj4u2g5nic17kg89vab3u6u5o?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=27d47c5594d4c371947a2b9b9617c233&t=68db54f9",
                                "width": 880
                            },
                            {
                                "fileid": "notes_pre_post/1040g3k031meshnuj4u305nic17kg89vaad300eo",
                                "height": 1508,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "notes_pre_post/1040g3k031meshnuj4u305nic17kg89vaad300eo",
                                "url": "",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/notes_pre_post/1040g3k031meshnuj4u305nic17kg89vaad300eo?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=4bd404316a5244308b362a06855d7380&t=68db54f9",
                                "width": 880
                            }
                        ],
                        "interaction_area": {
                            "status": false,
                            "text": "1",
                            "type": 1
                        },
                        "last_update_time": 0,
                        "liked": false,
                        "liked_count": 1,
                        "nice_count": 0,
                        "niced": false,
                        "note_attributes": [],
                        "result_from": "",
                        "shared_count": 0,
                        "tag_info": {
                            "title": "",
                            "type": ""
                        },
                        "timestamp": 1757936346,
                        "title": "逃不过的七年之痒？",
                        "type": "normal",
                        "update_time": 1757936393000,
                        "user": {
                            "followed": false,
                            "images": "https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31ms9tc9l4u005nic17kg89vair8g6og?imageView2/2/w/80/format/jpg",
                            "nickname": "AI科技观察员",
                            "red_id": "790488722",
                            "red_official_verified": false,
                            "red_official_verify_type": 0,
                            "show_red_official_verify_icon": false,
                            "track_duration": 0,
                            "userid": "5e4c09e900000000010027ea"
                        },
                        "widgets_context": "{\"flags\":{},\"author_id\":\"5e4c09e900000000010027ea\",\"author_name\":\"AI科技观察员\"}"
                    }
                },
                {
                    "model_type": "note",
                    "note": {
                        "advanced_widgets_groups": {
                            "groups": [
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "note_next_step",
                                        "second_jump_bar",
                                        "cooperate_binds",
                                        "note_collection",
                                        "rec_next_infos",
                                        "image_stickers",
                                        "image_filters",
                                        "product_review",
                                        "related_search",
                                        "cooperate_comment_component",
                                        "image_goods_cards",
                                        "ads_goods_cards",
                                        "ads_comment_component",
                                        "goods_card_v2",
                                        "image_template",
                                        "buyable_goods_card_v2",
                                        "ads_engage_bar",
                                        "challenge_card",
                                        "cooperate_engage_bar",
                                        "guide_post",
                                        "pgy_comment_component",
                                        "pgy_engage_bar",
                                        "bar_below_image",
                                        "aigc_collection",
                                        "co_produce",
                                        "widgets_ndb",
                                        "next_note_guide",
                                        "pgy_bbc_exp",
                                        "async_group",
                                        "super_activity",
                                        "widgets_enhance",
                                        "music_player",
                                        "soundtrack_player"
                                    ],
                                    "mode": 1
                                },
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "vote_stickers",
                                        "bullet_comment_lead",
                                        "note_search_box",
                                        "interact_pk",
                                        "interact_vote",
                                        "guide_heuristic",
                                        "share_to_msg",
                                        "follow_guide",
                                        "note_share_prompt_v1",
                                        "sync_group",
                                        "group_share",
                                        "share_guide_bubble",
                                        "widgets_share",
                                        "guide_navigator"
                                    ],
                                    "mode": 0
                                }
                            ]
                        },
                        "collected": false,
                        "collected_count": 0,
                        "comments_count": 0,
                        "corner_tag_info": [
                            {
                                "icon": "",
                                "location": -1,
                                "style": 0,
                                "text": "RAg1+e1uOHqmvbCfaFx8LpST1zGpYfUAD56S79Fiqa7nvZlkvE6idh9mID26RX03blPEX5Ipt2UsTePFOKGDy+3Zf80sRE1Zoj",
                                "text_en": "",
                                "type": "ubt_sig_token"
                            },
                            {
                                "icon": "http://picasso-static.xiaohongshu.com/fe-platform/e9b67af62f67d9d6cfac936f96ad10a85fdb868e.png",
                                "location": 5,
                                "style": 0,
                                "text": "3天前",
                                "text_en": "3 days ago",
                                "type": "publish_time"
                            },
                            {
                                "location": 0,
                                "poi_id": "42303031343057354F48",
                                "style": 0
                            }
                        ],
                        "cover_image_index": 0,
                        "debug_info_str": "",
                        "desc": "#小红书新人报道  #大家多多关照  #本人是新人请大家多多关照  #初来乍到请多关照  #美好生活从此开始  #新人来",
                        "extract_text_enabled": 0,
                        "geo_info": {
                            "distance": ""
                        },
                        "has_music": false,
                        "id": "68d69676000000001003d01f",
                        "images_list": [
                            {
                                "fileid": "notes_pre_post/1040g3k831mt8343gmg005q1lhm76s0dhgjo4ne0",
                                "height": 1511,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "notes_pre_post/1040g3k831mt8343gmg005q1lhm76s0dhgjo4ne0",
                                "url": "http://sns-na-i1.xhscdn.com/notes_pre_post/1040g3k831mt8343gmg005q1lhm76s0dhgjo4ne0?imageView2/2/w/576/format/webp/q/88|imageMogr2/strip&redImage/frame/0&ap=5&sc=SRH_PRV&sign=e4a0400c1c6822c5c6041a54776dc7b8&t=68db54f9",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/notes_pre_post/1040g3k831mt8343gmg005q1lhm76s0dhgjo4ne0?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=e4a0400c1c6822c5c6041a54776dc7b8&t=68db54f9",
                                "width": 1134
                            }
                        ],
                        "interaction_area": {
                            "status": false,
                            "text": "1",
                            "type": 1
                        },
                        "last_update_time": 0,
                        "liked": false,
                        "liked_count": 1,
                        "nice_count": 0,
                        "niced": false,
                        "note_attributes": [],
                        "result_from": "",
                        "shared_count": 0,
                        "tag_info": {
                            "title": "",
                            "type": ""
                        },
                        "timestamp": 1758893686,
                        "title": "我加入小红书啦🙋请多关照",
                        "type": "normal",
                        "update_time": 1758893727000,
                        "user": {
                            "followed": false,
                            "images": "https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31mt8kqj4li5g5q1lhm76s0dhvsgebr0?imageView2/2/w/80/format/jpg",
                            "nickname": "小罗在努力",
                            "red_id": "18952562403",
                            "red_official_verified": false,
                            "red_official_verify_type": 0,
                            "show_red_official_verify_icon": false,
                            "track_duration": 0,
                            "userid": "68358d8e000000001b0201b1"
                        },
                        "widgets_context": "{\"flags\":{},\"author_id\":\"68358d8e000000001b0201b1\",\"author_name\":\"小罗在努力\"}"
                    }
                },
                {
                    "model_type": "note",
                    "note": {
                        "advanced_widgets_groups": {
                            "groups": [
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "note_next_step",
                                        "second_jump_bar",
                                        "cooperate_binds",
                                        "note_collection",
                                        "rec_next_infos",
                                        "image_stickers",
                                        "image_filters",
                                        "product_review",
                                        "related_search",
                                        "cooperate_comment_component",
                                        "image_goods_cards",
                                        "ads_goods_cards",
                                        "ads_comment_component",
                                        "goods_card_v2",
                                        "image_template",
                                        "buyable_goods_card_v2",
                                        "ads_engage_bar",
                                        "challenge_card",
                                        "cooperate_engage_bar",
                                        "guide_post",
                                        "pgy_comment_component",
                                        "pgy_engage_bar",
                                        "bar_below_image",
                                        "aigc_collection",
                                        "co_produce",
                                        "widgets_ndb",
                                        "next_note_guide",
                                        "pgy_bbc_exp",
                                        "async_group",
                                        "super_activity",
                                        "widgets_enhance",
                                        "music_player",
                                        "soundtrack_player"
                                    ],
                                    "mode": 1
                                },
                                {
                                    "fetch_types": [
                                        "guos_test",
                                        "vote_stickers",
                                        "bullet_comment_lead",
                                        "note_search_box",
                                        "interact_pk",
                                        "interact_vote",
                                        "guide_heuristic",
                                        "share_to_msg",
                                        "follow_guide",
                                        "note_share_prompt_v1",
                                        "sync_group",
                                        "group_share",
                                        "share_guide_bubble",
                                        "widgets_share",
                                        "guide_navigator"
                                    ],
                                    "mode": 0
                                }
                            ]
                        },
                        "collected": false,
                        "collected_count": 18362,
                        "comments_count": 744,
                        "corner_tag_info": [
                            {
                                "icon": "",
                                "location": -1,
                                "style": 0,
                                "text": "RASyQ+NBkyxgUIes2pgEk8ldPmBH6IlAWUM00oISFziFb30jjA00o3Kdm0fOSnoFxpMVq00etiq03/KTLFztOEc1DVXwtFNhoG",
                                "text_en": "",
                                "type": "ubt_sig_token"
                            },
                            {
                                "icon": "http://picasso-static.xiaohongshu.com/fe-platform/e9b67af62f67d9d6cfac936f96ad10a85fdb868e.png",
                                "location": 5,
                                "style": 0,
                                "text": "09-06",
                                "text_en": "09-06",
                                "type": "publish_time"
                            }
                        ],
                        "cover_image_index": 0,
                        "debug_info_str": "",
                        "desc": "本来没有那么强的过秋欲望 汇总完 想过秋的心情抑制不住了！ 我都喜欢啊啊！ #每日穿搭  #舒适穿搭  #秋季穿搭",
                        "extract_text_enabled": 0,
                        "geo_info": {
                            "distance": ""
                        },
                        "has_music": false,
                        "id": "68bbc784000000001c008ffa",
                        "images_list": [
                            {
                                "fileid": "notes_pre_post/1040g3k831m326b61l8b049hocdjgm63l3ua4588",
                                "height": 2814,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "notes_pre_post/1040g3k831m326b61l8b049hocdjgm63l3ua4588",
                                "url": "http://sns-na-i1.xhscdn.com/notes_pre_post/1040g3k831m326b61l8b049hocdjgm63l3ua4588?imageView2/2/w/576/format/webp/q/88|imageMogr2/strip&redImage/frame/0&ap=5&sc=SRH_PRV&sign=0b792bb55bee9582b9fed76e2a26edb1&t=68db54f9",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/notes_pre_post/1040g3k831m326b61l8b049hocdjgm63l3ua4588?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=0b792bb55bee9582b9fed76e2a26edb1&t=68db54f9",
                                "width": 2028
                            },
                            {
                                "fileid": "notes_pre_post/1040g3k831m326b61l8bg49hocdjgm63lrth1lc0",
                                "height": 2824,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "notes_pre_post/1040g3k831m326b61l8bg49hocdjgm63lrth1lc0",
                                "url": "",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/notes_pre_post/1040g3k831m326b61l8bg49hocdjgm63lrth1lc0?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=a4fe0b51516723caeb5eed92df7c8da7&t=68db54f9",
                                "width": 1982
                            },
                            {
                                "fileid": "notes_pre_post/1040g3k831m326b61l8c049hocdjgm63lc9cokpg",
                                "height": 3434,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "notes_pre_post/1040g3k831m326b61l8c049hocdjgm63lc9cokpg",
                                "url": "",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/notes_pre_post/1040g3k831m326b61l8c049hocdjgm63lc9cokpg?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=e604ed5a5a8da10df904065d9243e2bb&t=68db54f9",
                                "width": 2333
                            },
                            {
                                "fileid": "notes_pre_post/1040g3k831m326b61l8cg49hocdjgm63llema23o",
                                "height": 3187,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "notes_pre_post/1040g3k831m326b61l8cg49hocdjgm63llema23o",
                                "url": "",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/notes_pre_post/1040g3k831m326b61l8cg49hocdjgm63llema23o?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=af9eee70c8440086a10aa244421a911c&t=68db54f9",
                                "width": 2225
                            },
                            {
                                "fileid": "notes_pre_post/1040g3k831m326b61l8d049hocdjgm63lc2mge00",
                                "height": 3494,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "notes_pre_post/1040g3k831m326b61l8d049hocdjgm63lc2mge00",
                                "url": "",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/notes_pre_post/1040g3k831m326b61l8d049hocdjgm63lc2mge00?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=8e9ed8fdc97efc15ec4ad9b09718e943&t=68db54f9",
                                "width": 2301
                            },
                            {
                                "fileid": "notes_pre_post/1040g3k031m326s2cli0g49hocdjgm63l5mh0ldg",
                                "height": 3417,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "notes_pre_post/1040g3k031m326s2cli0g49hocdjgm63l5mh0ldg",
                                "url": "",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/notes_pre_post/1040g3k031m326s2cli0g49hocdjgm63l5mh0ldg?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=9f6e76096eb898dcd4c69571c2cca99f&t=68db54f9",
                                "width": 2118
                            },
                            {
                                "fileid": "notes_pre_post/1040g3k031m326s2cli2g49hocdjgm63l6fk5cio",
                                "height": 2783,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "notes_pre_post/1040g3k031m326s2cli2g49hocdjgm63l6fk5cio",
                                "url": "",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/notes_pre_post/1040g3k031m326s2cli2g49hocdjgm63l6fk5cio?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=d5a794cf58975d13c46db821c6b1995d&t=68db54f9",
                                "width": 1804
                            },
                            {
                                "fileid": "notes_pre_post/1040g3k831m326b61l8dg49hocdjgm63lnfs42b8",
                                "height": 2732,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "notes_pre_post/1040g3k831m326b61l8dg49hocdjgm63lnfs42b8",
                                "url": "",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/notes_pre_post/1040g3k831m326b61l8dg49hocdjgm63lnfs42b8?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=e24e69f00d0ed70b50ac94cbbc38e134&t=68db54f9",
                                "width": 1842
                            },
                            {
                                "fileid": "notes_pre_post/1040g3k031m326s2cli0049hocdjgm63l99ftv6o",
                                "height": 2915,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "notes_pre_post/1040g3k031m326s2cli0049hocdjgm63l99ftv6o",
                                "url": "",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/notes_pre_post/1040g3k031m326s2cli0049hocdjgm63l99ftv6o?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=2d8d01bf63a7e7fc500630fe2940b689&t=68db54f9",
                                "width": 1923
                            },
                            {
                                "fileid": "notes_pre_post/1040g3k031m326s2cli3049hocdjgm63lr3pi1t8",
                                "height": 3161,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "notes_pre_post/1040g3k031m326s2cli3049hocdjgm63lr3pi1t8",
                                "url": "",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/notes_pre_post/1040g3k031m326s2cli3049hocdjgm63lr3pi1t8?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=43e5eb5f2fc54f7f23fc5d10cef94ee0&t=68db54f9",
                                "width": 2026
                            },
                            {
                                "fileid": "notes_pre_post/1040g3k031m326s2cli1049hocdjgm63l72j719g",
                                "height": 2891,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "notes_pre_post/1040g3k031m326s2cli1049hocdjgm63l72j719g",
                                "url": "",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/notes_pre_post/1040g3k031m326s2cli1049hocdjgm63l72j719g?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=9a1c82d9a04765b51740b3213cbef82a&t=68db54f9",
                                "width": 1780
                            },
                            {
                                "fileid": "notes_pre_post/1040g3k031m326s2cli1g49hocdjgm63lqkc59l8",
                                "height": 2787,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "notes_pre_post/1040g3k031m326s2cli1g49hocdjgm63lqkc59l8",
                                "url": "",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/notes_pre_post/1040g3k031m326s2cli1g49hocdjgm63lqkc59l8?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=312d175694e35551048bf44fd05a46fd&t=68db54f9",
                                "width": 1782
                            },
                            {
                                "fileid": "notes_pre_post/1040g3k031m326s2cli2049hocdjgm63l6oqd3r8",
                                "height": 2873,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "notes_pre_post/1040g3k031m326s2cli2049hocdjgm63l6oqd3r8",
                                "url": "",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/notes_pre_post/1040g3k031m326s2cli2049hocdjgm63l6oqd3r8?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=b61d05e74e74266bac9d8361bd63adc2&t=68db54f9",
                                "width": 1860
                            },
                            {
                                "fileid": "notes_pre_post/1040g3k031m326s2cli3g49hocdjgm63lavvn06o",
                                "height": 2757,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "notes_pre_post/1040g3k031m326s2cli3g49hocdjgm63lavvn06o",
                                "url": "",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/notes_pre_post/1040g3k031m326s2cli3g49hocdjgm63lavvn06o?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=f4206b173407751ea10e34174af7d13b&t=68db54f9",
                                "width": 1854
                            },
                            {
                                "fileid": "notes_pre_post/1040g3k031m326s2cli4049hocdjgm63ltvmjha0",
                                "height": 3484,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "notes_pre_post/1040g3k031m326s2cli4049hocdjgm63ltvmjha0",
                                "url": "",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/notes_pre_post/1040g3k031m326s2cli4049hocdjgm63ltvmjha0?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=3321f632f18471905de65e50aac1e906&t=68db54f9",
                                "width": 2294
                            },
                            {
                                "fileid": "notes_pre_post/1040g3k031m326s2cli4g49hocdjgm63l6ue5ltg",
                                "height": 2942,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "notes_pre_post/1040g3k031m326s2cli4g49hocdjgm63l6ue5ltg",
                                "url": "",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/notes_pre_post/1040g3k031m326s2cli4g49hocdjgm63l6ue5ltg?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=33a6ba5760e3a7f8b0fef18518f121dc&t=68db54f9",
                                "width": 1887
                            },
                            {
                                "fileid": "notes_pre_post/1040g3k031m326s2cli5049hocdjgm63lie2dffg",
                                "height": 3260,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "notes_pre_post/1040g3k031m326s2cli5049hocdjgm63lie2dffg",
                                "url": "",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/notes_pre_post/1040g3k031m326s2cli5049hocdjgm63lie2dffg?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=d5c6f1885e397eab50392fa4ed07b678&t=68db54f9",
                                "width": 2274
                            },
                            {
                                "fileid": "notes_pre_post/1040g3k031m326s2cli5g49hocdjgm63lu94oq30",
                                "height": 2703,
                                "need_load_original_image": false,
                                "original": "",
                                "trace_id": "notes_pre_post/1040g3k031m326s2cli5g49hocdjgm63lu94oq30",
                                "url": "",
                                "url_size_large": "http://sns-na-i1.xhscdn.com/notes_pre_post/1040g3k031m326s2cli5g49hocdjgm63lu94oq30?imageView2/2/w/1440/format/webp&ap=5&sc=SRH_DTL&sign=852338c832a81fec84fe249d82713c8e&t=68db54f9",
                                "width": 1931
                            }
                        ],
                        "interaction_area": {
                            "status": false,
                            "text": "25794",
                            "type": 1
                        },
                        "last_update_time": 0,
                        "liked": false,
                        "liked_count": 25794,
                        "nice_count": 0,
                        "niced": false,
                        "note_attributes": [],
                        "result_from": "",
                        "shared_count": 2245,
                        "tag_info": {
                            "title": "",
                            "type": ""
                        },
                        "timestamp": 1757136772,
                        "title": "回顾一下去年舒适的秋季通勤穿搭",
                        "type": "normal",
                        "update_time": 1757905752000,
                        "user": {
                            "followed": false,
                            "images": "https://sns-avatar-qc.xhscdn.com/avatar/609619e6b64912d68662b1e9.jpg?imageView2/2/w/80/format/jpg",
                            "nickname": "丧并努力着的阿悦",
                            "red_id": "624784252",
                            "red_official_verified": false,
                            "red_official_verify_type": 0,
                            "show_red_official_verify_icon": false,
                            "track_duration": 0,
                            "userid": "592c270ba9b2ed1c16791875"
                        },
                        "widgets_context": "{\"flags\":{},\"author_id\":\"592c270ba9b2ed1c16791875\",\"author_name\":\"丧并努力着的阿悦\"}"
                    }
                }
            ],
            "query_debug_info": {
                "is_forbidden": false
            },
            "query_intent": {
                "goodsIntent": 1,
                "low_supply_intent": false,
                "search_ask_intent": false
            },
            "query_type": 0,
            "request_dqa_instant": false,
            "search_dqa_new_page_exp": 0,
            "search_pull_down_opt_exp": 1,
            "service_status": "{\"filter\":\"not_required\",\"note\":\"success\",\"onebox\":\"not_required\",\"cost\":{\"all\":444,\"zone\":\"alhz1\"}}",
            "show_single_col": false,
            "strategy_info": {
                "query_average_impression_count": 19,
                "query_can_guide_to_feed": true
            }
        },
        "msg": "成功",
        "searchId": "2fe8fn7x7pzee1m5zdvk0",
        "sessionId": "2fe8fn7xckif8fg4tro5c",
        "success": true
    },
    "docs": "https://api.tikhub.io/#/Xiaohongshu-App-API/search_notes_api_v1_xiaohongshu_app_search_notes_get",
    "message": "Request successful. This request will incur a charge.",
    "message_zh": "请求成功，本次请求将被计费。",
    "params": {
        "filter_note_time": "Within one week",
        "filter_note_type": "不限",
        "keyword": "790488722",
        "page": "1",
        "search_id": "",
        "session_id": "",
        "sort_type": "general"
    },
    "request_id": "6181915e-d8b6-4a5f-a59f-9ff3524fdb8e",
    "router": "/api/v1/xiaohongshu/app/search_notes",
    "support": "Discord: https://discord.gg/aMEAS8Xsvz",
    "time": "2025-09-28 17:56:43",
    "time_stamp": 1759107403,
    "time_zone": "America/Los_Angeles"
}