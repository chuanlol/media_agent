Twitter_Search
GET
/tools/twitter/web/fetch_search_timeline
Request
Query Params
keyword
string 
required
Search keyword
Example:
ai
cursor
string 
optional
Default is None, used for paging, obtained from the last request
Header Params
Authorization
string 
optional
Example:
Bearer {{YOUR_API_KEY}}

import requests

url = "https://api.302.ai/tools/twitter/web/fetch_search_timeline?keyword=ai&search_type=Top&cursor"

payload={}
headers = {
   'Authorization': 'Bearer sk-QUPORgC99qqgAjIx1FYRXT9TvxAhv5RwqX2b9vfOe291lJlT'
}

response = requests.request("GET", url, headers=headers, data=payload)

print(response.text)

{
    "cache_message": "This request will be cached. You can access the cached result directly using the URL below, valid for 24 hours.",
    "cache_message_zh": "本次请求将被缓存，你可以使用下面的 URL 直接访问缓存结果，有效期为 24 小时。",
    "cache_url": "https://cache.tikhub.io/api/v1/cache/public/370f190b-f79e-4fdb-a2eb-5ccd26c454f8?sign=853cf869e666191f333974d57d592507f633fec7dd4990a6b47d8661c94fa1a4",
    "code": 200,
    "data": {
        "next_cursor": "DAACCgACG1Q6tY9AJxAKAAMbVDq1jz_Y8AgABAAAAAILAAUAAADQRW1QQzZ3QUFBZlEvZ0dKTjB2R3AvQUFBQUJFYlUzemV4TmNRYUJ0UThwL2wyOEdkRzB0b1JVYVdjQzBiVHpIK1pOcVE3eHRUYXNEMEZwQVlHMU14YjdHWFFSc2JTMzN1dFJjZ1B4cmZkcDVrMWxIREcwelo2dDRiVWFrYlU4SjJYdGNnNkJ0UTRpbEZHaEMwR3B1eXlSb2FZRUFiUzBWdm54c1JTeHRUc0k1VjE3SEpHMUN5MU01Ym9ZWWJUOGhsWmxyQmtCczRPMUVnMnlGQwgABgAAAAAIAAcAAAAADAAICgABGpuyyRoaYEAAAAA",
        "prev_cursor": "DAACCgACG1Q6tY9AJxAKAAMbVDq1jz_Y8AgABAAAAAELAAUAAADQRW1QQzZ3QUFBZlEvZ0dKTjB2R3AvQUFBQUJFYlUzemV4TmNRYUJ0UThwL2wyOEdkRzB0b1JVYVdjQzBiVHpIK1pOcVE3eHRUYXNEMEZwQVlHMU14YjdHWFFSc2JTMzN1dFJjZ1B4cmZkcDVrMWxIREcwelo2dDRiVWFrYlU4SjJYdGNnNkJ0UTRpbEZHaEMwR3B1eXlSb2FZRUFiUzBWdm54c1JTeHRUc0k1VjE3SEpHMUN5MU01Ym9ZWWJUOGhsWmxyQmtCczRPMUVnMnlGQwgABgAAAAAIAAcAAAAADAAICgABGpuyyRoaYEAAAAA",
        "status": "ok",
        "timeline": [
            {
                "bookmarks": 2430,
                "conversation_id": "1967846530867695855",
                "created_at": "Tue Sep 16 07:02:28 +0000 2025",
                "entities": {
                    "hashtags": [],
                    "media": [
                        {
                            "display_url": "pic.x.com/6SLLD2mm6r",
                            "expanded_url": "https://x.com/DataChaz/status/1967846530867695855/photo/1",
                            "ext_media_availability": {
                                "status": "Available"
                            },
                            "features": {
                                "large": {
                                    "faces": [
                                        {
                                            "h": 374,
                                            "w": 374,
                                            "x": 884,
                                            "y": 860
                                        }
                                    ]
                                },
                                "medium": {
                                    "faces": [
                                        {
                                            "h": 259,
                                            "w": 259,
                                            "x": 613,
                                            "y": 597
                                        }
                                    ]
                                },
                                "orig": {
                                    "faces": [
                                        {
                                            "h": 374,
                                            "w": 374,
                                            "x": 884,
                                            "y": 860
                                        }
                                    ]
                                },
                                "small": {
                                    "faces": [
                                        {
                                            "h": 147,
                                            "w": 147,
                                            "x": 347,
                                            "y": 338
                                        }
                                    ]
                                }
                            },
                            "id_str": "1967846524618149888",
                            "indices": [
                                90,
                                113
                            ],
                            "media_key": "3_1967846524618149888",
                            "media_results": {
                                "result": {
                                    "media_key": "3_1967846524618149888"
                                }
                            },
                            "media_url_https": "https://pbs.twimg.com/media/G08x_PBaEAAXB1s.png",
                            "original_info": {
                                "focus_rects": [
                                    {
                                        "h": 813,
                                        "w": 1452,
                                        "x": 0,
                                        "y": 0
                                    },
                                    {
                                        "h": 1452,
                                        "w": 1452,
                                        "x": 0,
                                        "y": 0
                                    },
                                    {
                                        "h": 1655,
                                        "w": 1452,
                                        "x": 0,
                                        "y": 0
                                    },
                                    {
                                        "h": 1728,
                                        "w": 864,
                                        "x": 0,
                                        "y": 0
                                    },
                                    {
                                        "h": 1728,
                                        "w": 1452,
                                        "x": 0,
                                        "y": 0
                                    }
                                ],
                                "height": 1728,
                                "width": 1452
                            },
                            "sizes": {
                                "large": {
                                    "h": 1728,
                                    "resize": "fit",
                                    "w": 1452
                                },
                                "medium": {
                                    "h": 1200,
                                    "resize": "fit",
                                    "w": 1008
                                },
                                "small": {
                                    "h": 680,
                                    "resize": "fit",
                                    "w": 571
                                },
                                "thumb": {
                                    "h": 150,
                                    "resize": "crop",
                                    "w": 150
                                }
                            },
                            "type": "photo",
                            "url": "https://t.co/6SLLD2mm6r"
                        },
                        {
                            "display_url": "pic.x.com/6SLLD2mm6r",
                            "expanded_url": "https://x.com/DataChaz/status/1967846530867695855/photo/1",
                            "ext_media_availability": {
                                "status": "Available"
                            },
                            "features": {
                                "large": {
                                    "faces": []
                                },
                                "medium": {
                                    "faces": []
                                },
                                "orig": {
                                    "faces": []
                                },
                                "small": {
                                    "faces": []
                                }
                            },
                            "id_str": "1967846528158158848",
                            "indices": [
                                90,
                                113
                            ],
                            "media_key": "3_1967846528158158848",
                            "media_results": {
                                "result": {
                                    "media_key": "3_1967846528158158848"
                                }
                            },
                            "media_url_https": "https://pbs.twimg.com/media/G08x_cNaUAAvH3q.png",
                            "original_info": {
                                "focus_rects": [
                                    {
                                        "h": 788,
                                        "w": 1408,
                                        "x": 0,
                                        "y": 488
                                    },
                                    {
                                        "h": 1408,
                                        "w": 1408,
                                        "x": 0,
                                        "y": 178
                                    },
                                    {
                                        "h": 1605,
                                        "w": 1408,
                                        "x": 0,
                                        "y": 79
                                    },
                                    {
                                        "h": 1684,
                                        "w": 842,
                                        "x": 566,
                                        "y": 0
                                    },
                                    {
                                        "h": 1684,
                                        "w": 1408,
                                        "x": 0,
                                        "y": 0
                                    }
                                ],
                                "height": 1684,
                                "width": 1408
                            },
                            "sizes": {
                                "large": {
                                    "h": 1684,
                                    "resize": "fit",
                                    "w": 1408
                                },
                                "medium": {
                                    "h": 1200,
                                    "resize": "fit",
                                    "w": 1003
                                },
                                "small": {
                                    "h": 680,
                                    "resize": "fit",
                                    "w": 569
                                },
                                "thumb": {
                                    "h": 150,
                                    "resize": "crop",
                                    "w": 150
                                }
                            },
                            "type": "photo",
                            "url": "https://t.co/6SLLD2mm6r"
                        }
                    ],
                    "symbols": [],
                    "timestamps": [],
                    "urls": [],
                    "user_mentions": [
                        {
                            "id_str": "113130846",
                            "indices": [
                                34,
                                46
                            ],
                            "name": "Y Combinator",
                            "screen_name": "ycombinator"
                        }
                    ]
                },
                "favorites": 1105,
                "lang": "en",
                "media": {
                    "photo": [
                        {
                            "id": "1967846524618149888",
                            "media_url_https": "https://pbs.twimg.com/media/G08x_PBaEAAXB1s.png",
                            "sizes": {
                                "h": 1200,
                                "w": 1008
                            }
                        },
                        {
                            "id": "1967846528158158848",
                            "media_url_https": "https://pbs.twimg.com/media/G08x_cNaUAAvH3q.png",
                            "sizes": {
                                "h": 1200,
                                "w": 1003
                            }
                        }
                    ]
                },
                "quotes": 15,
                "replies": 19,
                "retweets": 179,
                "screen_name": "DataChaz",
                "source": "<a href=\"https://typefully.com/\" rel=\"nofollow\">Typefully</a>",
                "text": "A must-bookmark for vibe-coders.\n\n@YCombinator’s guide to making the most of vibe coding: https://t.co/6SLLD2mm6r",
                "tweet_id": "1967846530867695855",
                "type": "tweet",
                "user_info": {
                    "avatar": "https://pbs.twimg.com/profile_images/1967672234056523776/FoFd2843_normal.jpg",
                    "cover_image": "https://pbs.twimg.com/profile_banners/19628766/1749479549",
                    "created_at": "Wed Jan 28 01:11:07 +0000 2009",
                    "description": "Ex @Streamlit @Snowflake Maestro 🪄 • X about AI agents, LLMs, web apps, Python & SEO • My ❤️ is open source • DM for collabs 📩",
                    "favourites_count": 84914,
                    "followers_count": 137215,
                    "friends_count": 45232,
                    "location": "London 🇬🇧 ⇆ 🇫🇷 Pyrenees",
                    "name": "Charly Wargnier",
                    "rest_id": "19628766",
                    "screen_name": "DataChaz",
                    "verified": true,
                    "verified_type": null
                },
                "views": "247726"
            },
            {
                "bookmarks": 9,
                "conversation_id": "1968321704041779380",
                "created_at": "Wed Sep 17 14:30:38 +0000 2025",
                "entities": {
                    "hashtags": [],
                    "media": [
                        {
                            "display_url": "pic.x.com/FLu915VsZt",
                            "expanded_url": "https://x.com/_devJNS/status/1968321704041779380/photo/1",
                            "ext_media_availability": {
                                "status": "Available"
                            },
                            "features": {
                                "large": {
                                    "faces": [
                                        {
                                            "h": 197,
                                            "w": 197,
                                            "x": 368,
                                            "y": 104
                                        }
                                    ]
                                },
                                "medium": {
                                    "faces": [
                                        {
                                            "h": 197,
                                            "w": 197,
                                            "x": 368,
                                            "y": 104
                                        }
                                    ]
                                },
                                "orig": {
                                    "faces": [
                                        {
                                            "h": 197,
                                            "w": 197,
                                            "x": 368,
                                            "y": 104
                                        }
                                    ]
                                },
                                "small": {
                                    "faces": [
                                        {
                                            "h": 117,
                                            "w": 117,
                                            "x": 220,
                                            "y": 62
                                        }
                                    ]
                                }
                            },
                            "id_str": "1968321696298860544",
                            "indices": [
                                61,
                                84
                            ],
                            "media_key": "3_1968321696298860544",
                            "media_results": {
                                "result": {
                                    "media_key": "3_1968321696298860544"
                                }
                            },
                            "media_url_https": "https://pbs.twimg.com/media/G1DiJ3eWgAA8U_k.jpg",
                            "original_info": {
                                "focus_rects": [
                                    {
                                        "h": 637,
                                        "w": 1137,
                                        "x": 0,
                                        "y": 0
                                    },
                                    {
                                        "h": 651,
                                        "w": 651,
                                        "x": 158,
                                        "y": 0
                                    },
                                    {
                                        "h": 651,
                                        "w": 571,
                                        "x": 198,
                                        "y": 0
                                    },
                                    {
                                        "h": 651,
                                        "w": 326,
                                        "x": 320,
                                        "y": 0
                                    },
                                    {
                                        "h": 651,
                                        "w": 1137,
                                        "x": 0,
                                        "y": 0
                                    }
                                ],
                                "height": 651,
                                "width": 1137
                            },
                            "sizes": {
                                "large": {
                                    "h": 651,
                                    "resize": "fit",
                                    "w": 1137
                                },
                                "medium": {
                                    "h": 651,
                                    "resize": "fit",
                                    "w": 1137
                                },
                                "small": {
                                    "h": 389,
                                    "resize": "fit",
                                    "w": 680
                                },
                                "thumb": {
                                    "h": 150,
                                    "resize": "crop",
                                    "w": 150
                                }
                            },
                            "type": "photo",
                            "url": "https://t.co/FLu915VsZt"
                        }
                    ],
                    "symbols": [],
                    "timestamps": [],
                    "urls": [],
                    "user_mentions": []
                },
                "favorites": 367,
                "lang": "en",
                "media": {
                    "photo": [
                        {
                            "id": "1968321696298860544",
                            "media_url_https": "https://pbs.twimg.com/media/G1DiJ3eWgAA8U_k.jpg",
                            "sizes": {
                                "h": 651,
                                "w": 1137
                            }
                        }
                    ]
                },
                "quotes": 5,
                "replies": 28,
                "retweets": 22,
                "screen_name": "_devJNS",
                "source": "<a href=\"http://twitter.com/download/android\" rel=\"nofollow\">Twitter for Android</a>",
                "text": "senior developers when someone says they vibe coded the app. https://t.co/FLu915VsZt",
                "tweet_id": "1968321704041779380",
                "type": "tweet",
                "user_info": {
                    "avatar": "https://pbs.twimg.com/profile_images/1962648609494581248/6zVAS6dU_normal.jpg",
                    "cover_image": "https://pbs.twimg.com/profile_banners/1616132591110832128/1756767018",
                    "created_at": "Thu Jan 19 17:57:23 +0000 2023",
                    "description": "21. software engineer → building and learning",
                    "favourites_count": 45222,
                    "followers_count": 22456,
                    "friends_count": 2316,
                    "location": "tsverse",
                    "name": "⚡JNS⚡ 𝕩",
                    "rest_id": "1616132591110832128",
                    "screen_name": "_devJNS",
                    "verified": true,
                    "verified_type": null
                },
                "views": "7540"
            },
            {
                "bookmarks": 1951,
                "conversation_id": "1936396787461280195",
                "created_at": "Sat Jun 21 12:12:25 +0000 2025",
                "entities": {
                    "hashtags": [],
                    "media": [
                        {
                            "additional_media_info": {
                                "monetizable": false
                            },
                            "allow_download_status": {
                                "allow_download": true
                            },
                            "display_url": "pic.x.com/awmuoHnYRb",
                            "expanded_url": "https://x.com/DavidOndrej1/status/1936396787461280195/video/1",
                            "ext_media_availability": {
                                "status": "Available"
                            },
                            "id_str": "1936363981087674368",
                            "indices": [
                                78,
                                101
                            ],
                            "media_key": "13_1936363981087674368",
                            "media_results": {
                                "result": {
                                    "media_key": "13_1936363981087674368"
                                }
                            },
                            "media_url_https": "https://pbs.twimg.com/amplify_video_thumb/1936363981087674368/img/p-cQy_m3aHdtcA3B.jpg",
                            "original_info": {
                                "focus_rects": [],
                                "height": 1080,
                                "width": 1920
                            },
                            "sizes": {
                                "large": {
                                    "h": 1080,
                                    "resize": "fit",
                                    "w": 1920
                                },
                                "medium": {
                                    "h": 675,
                                    "resize": "fit",
                                    "w": 1200
                                },
                                "small": {
                                    "h": 383,
                                    "resize": "fit",
                                    "w": 680
                                },
                                "thumb": {
                                    "h": 150,
                                    "resize": "crop",
                                    "w": 150
                                }
                            },
                            "type": "video",
                            "url": "https://t.co/awmuoHnYRb",
                            "video_info": {
                                "aspect_ratio": [
                                    16,
                                    9
                                ],
                                "duration_millis": 3034233,
                                "variants": [
                                    {
                                        "content_type": "application/x-mpegURL",
                                        "url": "https://video.twimg.com/amplify_video/1936363981087674368/pl/XYUSkhZZIrTnAyTO.m3u8?tag=21&v=11c"
                                    },
                                    {
                                        "bitrate": 256000,
                                        "content_type": "video/mp4",
                                        "url": "https://video.twimg.com/amplify_video/1936363981087674368/vid/avc1/480x270/JuWLY9MAN4YH-1gp.mp4?tag=21"
                                    },
                                    {
                                        "bitrate": 832000,
                                        "content_type": "video/mp4",
                                        "url": "https://video.twimg.com/amplify_video/1936363981087674368/vid/avc1/640x360/uaG5ILHQOfWVCt-4.mp4?tag=21"
                                    },
                                    {
                                        "bitrate": 2176000,
                                        "content_type": "video/mp4",
                                        "url": "https://video.twimg.com/amplify_video/1936363981087674368/vid/avc1/1280x720/1oYzmKERBYxRd5hM.mp4?tag=21"
                                    },
                                    {
                                        "bitrate": 10368000,
                                        "content_type": "video/mp4",
                                        "url": "https://video.twimg.com/amplify_video/1936363981087674368/vid/avc1/1920x1080/wUMgFPxFOGhfLGCi.mp4?tag=21"
                                    }
                                ]
                            }
                        }
                    ],
                    "symbols": [],
                    "timestamps": [],
                    "urls": [],
                    "user_mentions": []
                },
                "favorites": 1004,
                "lang": "en",
                "media": {
                    "video": [
                        {
                            "aspect_ratio": [
                                16,
                                9
                            ],
                            "duration": 3034233,
                            "id": "1936363981087674368",
                            "media_url_https": "https://pbs.twimg.com/amplify_video_thumb/1936363981087674368/img/p-cQy_m3aHdtcA3B.jpg",
                            "original_info": {
                                "focus_rects": [],
                                "height": 1080,
                                "width": 1920
                            },
                            "variants": [
                                {
                                    "content_type": "application/x-mpegURL",
                                    "url": "https://video.twimg.com/amplify_video/1936363981087674368/pl/XYUSkhZZIrTnAyTO.m3u8?tag=21&v=11c"
                                },
                                {
                                    "bitrate": 256000,
                                    "content_type": "video/mp4",
                                    "url": "https://video.twimg.com/amplify_video/1936363981087674368/vid/avc1/480x270/JuWLY9MAN4YH-1gp.mp4?tag=21"
                                },
                                {
                                    "bitrate": 832000,
                                    "content_type": "video/mp4",
                                    "url": "https://video.twimg.com/amplify_video/1936363981087674368/vid/avc1/640x360/uaG5ILHQOfWVCt-4.mp4?tag=21"
                                },
                                {
                                    "bitrate": 2176000,
                                    "content_type": "video/mp4",
                                    "url": "https://video.twimg.com/amplify_video/1936363981087674368/vid/avc1/1280x720/1oYzmKERBYxRd5hM.mp4?tag=21"
                                },
                                {
                                    "bitrate": 10368000,
                                    "content_type": "video/mp4",
                                    "url": "https://video.twimg.com/amplify_video/1936363981087674368/vid/avc1/1920x1080/wUMgFPxFOGhfLGCi.mp4?tag=21"
                                }
                            ]
                        }
                    ]
                },
                "quotes": 4,
                "replies": 38,
                "retweets": 135,
                "screen_name": "DavidOndrej1",
                "source": "<a href=\"https://mobile.twitter.com\" rel=\"nofollow\">Twitter Web App</a>",
                "text": "If you're not using this vibe coding setup, you’re falling behind.\n\ntrust me. https://t.co/awmuoHnYRb",
                "tweet_id": "1936396787461280195",
                "type": "tweet",
                "user_info": {
                    "avatar": "https://pbs.twimg.com/profile_images/1648700022563696642/fkEMa1qo_normal.jpg",
                    "cover_image": "https://pbs.twimg.com/profile_banners/1648699406760255488/1681915960",
                    "created_at": "Wed Apr 19 14:46:25 +0000 2023",
                    "description": "founder https://t.co/kzUPesJMme",
                    "favourites_count": 41035,
                    "followers_count": 16683,
                    "friends_count": 1221,
                    "location": "have AI do your tasks 👉",
                    "name": "David Ondrej",
                    "rest_id": "1648699406760255488",
                    "screen_name": "DavidOndrej1",
                    "verified": true,
                    "verified_type": null
                },
                "views": "63033"
            },
            {
                "bookmarks": 6234,
                "conversation_id": "1917322643172384832",
                "created_at": "Tue Apr 29 20:58:34 +0000 2025",
                "entities": {
                    "hashtags": [],
                    "media": [
                        {
                            "display_url": "pic.x.com/oQ7wCe9Rka",
                            "expanded_url": "https://x.com/aaditsh/status/1917322643172384832/photo/1",
                            "ext_media_availability": {
                                "status": "Available"
                            },
                            "features": {
                                "large": {
                                    "faces": []
                                },
                                "medium": {
                                    "faces": []
                                },
                                "orig": {
                                    "faces": []
                                },
                                "small": {
                                    "faces": []
                                }
                            },
                            "id_str": "1917322639816945664",
                            "indices": [
                                45,
                                68
                            ],
                            "media_key": "3_1917322639816945664",
                            "media_results": {
                                "result": {
                                    "media_key": "3_1917322639816945664"
                                }
                            },
                            "media_url_https": "https://pbs.twimg.com/media/GpuyyFIacAA8X9U.jpg",
                            "original_info": {
                                "focus_rects": [
                                    {
                                        "h": 586,
                                        "w": 1046,
                                        "x": 0,
                                        "y": 0
                                    },
                                    {
                                        "h": 1046,
                                        "w": 1046,
                                        "x": 0,
                                        "y": 0
                                    },
                                    {
                                        "h": 1192,
                                        "w": 1046,
                                        "x": 0,
                                        "y": 0
                                    },
                                    {
                                        "h": 2048,
                                        "w": 1024,
                                        "x": 22,
                                        "y": 0
                                    },
                                    {
                                        "h": 2048,
                                        "w": 1046,
                                        "x": 0,
                                        "y": 0
                                    }
                                ],
                                "height": 2048,
                                "width": 1046
                            },
                            "sizes": {
                                "large": {
                                    "h": 2048,
                                    "resize": "fit",
                                    "w": 1046
                                },
                                "medium": {
                                    "h": 1200,
                                    "resize": "fit",
                                    "w": 613
                                },
                                "small": {
                                    "h": 680,
                                    "resize": "fit",
                                    "w": 347
                                },
                                "thumb": {
                                    "h": 150,
                                    "resize": "crop",
                                    "w": 150
                                }
                            },
                            "type": "photo",
                            "url": "https://t.co/oQ7wCe9Rka"
                        }
                    ],
                    "symbols": [],
                    "timestamps": [],
                    "urls": [],
                    "user_mentions": []
                },
                "favorites": 2797,
                "lang": "en",
                "media": {
                    "photo": [
                        {
                            "id": "1917322639816945664",
                            "media_url_https": "https://pbs.twimg.com/media/GpuyyFIacAA8X9U.jpg",
                            "sizes": {
                                "h": 1200,
                                "w": 613
                            }
                        }
                    ]
                },
                "quotes": 15,
                "replies": 56,
                "retweets": 200,
                "screen_name": "aaditsh",
                "source": "<a href=\"https://typefully.com/\" rel=\"nofollow\">Typefully</a>",
                "text": "This is the only vibe coding guide you need: https://t.co/oQ7wCe9Rka",
                "tweet_id": "1917322643172384832",
                "type": "tweet",
                "user_info": {
                    "avatar": "https://pbs.twimg.com/profile_images/1923956042204839937/zkFMLRro_normal.jpg",
                    "cover_image": "https://pbs.twimg.com/profile_banners/1273505391553449985/1751978903",
                    "created_at": "Thu Jun 18 06:39:24 +0000 2020",
                    "description": "AI investor, engineer, creator, entrepreneur. Tools & resources to implement in your business. Newsletter: https://t.co/VSQ06LS1g9",
                    "favourites_count": 30107,
                    "followers_count": 520602,
                    "friends_count": 225,
                    "location": "Campaigns → ",
                    "name": "Aadit Sheth",
                    "rest_id": "1273505391553449985",
                    "screen_name": "aaditsh",
                    "verified": true,
                    "verified_type": null
                },
                "views": "396600"
            },
            {
                "bookmarks": 164,
                "conversation_id": "1967186740025971113",
                "created_at": "Sun Sep 14 11:20:42 +0000 2025",
                "entities": {
                    "hashtags": [],
                    "media": [
                        {
                            "allow_download_status": {
                                "allow_download": true
                            },
                            "display_url": "pic.x.com/pWs8eT98Cp",
                            "expanded_url": "https://x.com/kshvbgde/status/1967186740025971113/photo/1",
                            "ext_media_availability": {
                                "status": "Available"
                            },
                            "features": {
                                "large": {
                                    "faces": [
                                        {
                                            "h": 65,
                                            "w": 65,
                                            "x": 342,
                                            "y": 260
                                        }
                                    ]
                                },
                                "medium": {
                                    "faces": [
                                        {
                                            "h": 65,
                                            "w": 65,
                                            "x": 342,
                                            "y": 260
                                        }
                                    ]
                                },
                                "orig": {
                                    "faces": [
                                        {
                                            "h": 65,
                                            "w": 65,
                                            "x": 342,
                                            "y": 260
                                        }
                                    ]
                                },
                                "small": {
                                    "faces": [
                                        {
                                            "h": 46,
                                            "w": 46,
                                            "x": 242,
                                            "y": 184
                                        }
                                    ]
                                }
                            },
                            "id_str": "1967186527504789504",
                            "indices": [
                                97,
                                120
                            ],
                            "media_key": "3_1967186527504789504",
                            "media_results": {
                                "result": {
                                    "media_key": "3_1967186527504789504"
                                }
                            },
                            "media_url_https": "https://pbs.twimg.com/media/G0zZuWLbcAAL4sf.jpg",
                            "original_info": {
                                "focus_rects": [
                                    {
                                        "h": 533,
                                        "w": 952,
                                        "x": 7,
                                        "y": 0
                                    },
                                    {
                                        "h": 533,
                                        "w": 533,
                                        "x": 426,
                                        "y": 0
                                    },
                                    {
                                        "h": 533,
                                        "w": 468,
                                        "x": 460,
                                        "y": 0
                                    },
                                    {
                                        "h": 533,
                                        "w": 267,
                                        "x": 561,
                                        "y": 0
                                    },
                                    {
                                        "h": 533,
                                        "w": 959,
                                        "x": 0,
                                        "y": 0
                                    }
                                ],
                                "height": 533,
                                "width": 959
                            },
                            "sizes": {
                                "large": {
                                    "h": 533,
                                    "resize": "fit",
                                    "w": 959
                                },
                                "medium": {
                                    "h": 533,
                                    "resize": "fit",
                                    "w": 959
                                },
                                "small": {
                                    "h": 378,
                                    "resize": "fit",
                                    "w": 680
                                },
                                "thumb": {
                                    "h": 150,
                                    "resize": "crop",
                                    "w": 150
                                }
                            },
                            "type": "photo",
                            "url": "https://t.co/pWs8eT98Cp"
                        }
                    ],
                    "symbols": [],
                    "timestamps": [],
                    "urls": [],
                    "user_mentions": []
                },
                "favorites": 2560,
                "lang": "en",
                "media": {
                    "photo": [
                        {
                            "id": "1967186527504789504",
                            "media_url_https": "https://pbs.twimg.com/media/G0zZuWLbcAAL4sf.jpg",
                            "sizes": {
                                "h": 533,
                                "w": 959
                            }
                        }
                    ]
                },
                "quotes": 15,
                "replies": 76,
                "retweets": 112,
                "screen_name": "kshvbgde",
                "source": "<a href=\"https://mobile.twitter.com\" rel=\"nofollow\">Twitter Web App</a>",
                "text": "&gt; you vibe code an app\n&gt; it has bugs\n&gt; you learn to fix it\n&gt; boom you're a developer https://t.co/pWs8eT98Cp",
                "tweet_id": "1967186740025971113",
                "type": "tweet",
                "user_info": {
                    "avatar": "https://pbs.twimg.com/profile_images/1965508399459958784/oEVD5L9k_normal.jpg",
                    "cover_image": "https://pbs.twimg.com/profile_banners/1821746954616832000/1757960434",
                    "created_at": "Fri Aug 09 03:15:08 +0000 2024",
                    "description": "21, design engineer. I sometimes talk about tech.",
                    "favourites_count": 24686,
                    "followers_count": 6211,
                    "friends_count": 818,
                    "location": "",
                    "name": "keshav",
                    "rest_id": "1821746954616832000",
                    "screen_name": "kshvbgde",
                    "verified": true,
                    "verified_type": null
                },
                "views": "43912"
            },
            {
                "bookmarks": 1588,
                "conversation_id": "1969054758318051432",
                "created_at": "Fri Sep 19 15:03:32 +0000 2025",
                "entities": {
                    "hashtags": [],
                    "media": [
                        {
                            "allow_download_status": {
                                "allow_download": true
                            },
                            "display_url": "pic.x.com/ESM3Bp07Zp",
                            "expanded_url": "https://x.com/DavidKPiano/status/1969054758318051432/photo/1",
                            "ext_alt_text": "Before\n<table>\n  <tr>\n    <td className=\"px-3 py-2\">CSS</td>\n    <td className=\"px-3 py-2\">Great</td>\n  </tr>\n  <tr>\n    <td className=\"px-3 py-2\">Tailwind</td>\n    <td className=\"px-3 py-2\">Fine</td>\n  </tr>\n</table>\n\nAfter\n<table className=\"[&_td]:px-3 [&_td]:py-2\">\n  <tr>\n    <td>CSS</td>\n    <td>Great</td>\n  </tr>\n  <tr>\n    <td>Tailwind</td>\n    <td>Fine</td>\n  </tr>\n</table>",
                            "ext_media_availability": {
                                "status": "Available"
                            },
                            "features": {
                                "large": {
                                    "faces": [
                                        {
                                            "h": 42,
                                            "w": 42,
                                            "x": 493,
                                            "y": 286
                                        }
                                    ]
                                },
                                "medium": {
                                    "faces": [
                                        {
                                            "h": 42,
                                            "w": 42,
                                            "x": 493,
                                            "y": 286
                                        }
                                    ]
                                },
                                "orig": {
                                    "faces": [
                                        {
                                            "h": 42,
                                            "w": 42,
                                            "x": 493,
                                            "y": 286
                                        }
                                    ]
                                },
                                "small": {
                                    "faces": [
                                        {
                                            "h": 29,
                                            "w": 29,
                                            "x": 351,
                                            "y": 203
                                        }
                                    ]
                                }
                            },
                            "id_str": "1969054260626165761",
                            "indices": [
                                201,
                                224
                            ],
                            "media_key": "3_1969054260626165761",
                            "media_results": {
                                "result": {
                                    "media_key": "3_1969054260626165761"
                                }
                            },
                            "media_url_https": "https://pbs.twimg.com/media/G1N8auQXkAEELh8.jpg",
                            "original_info": {
                                "focus_rects": [
                                    {
                                        "h": 437,
                                        "w": 780,
                                        "x": 0,
                                        "y": 282
                                    },
                                    {
                                        "h": 780,
                                        "w": 780,
                                        "x": 0,
                                        "y": 110
                                    },
                                    {
                                        "h": 889,
                                        "w": 780,
                                        "x": 0,
                                        "y": 56
                                    },
                                    {
                                        "h": 954,
                                        "w": 477,
                                        "x": 152,
                                        "y": 0
                                    },
                                    {
                                        "h": 954,
                                        "w": 780,
                                        "x": 0,
                                        "y": 0
                                    }
                                ],
                                "height": 954,
                                "width": 780
                            },
                            "sizes": {
                                "large": {
                                    "h": 954,
                                    "resize": "fit",
                                    "w": 780
                                },
                                "medium": {
                                    "h": 954,
                                    "resize": "fit",
                                    "w": 780
                                },
                                "small": {
                                    "h": 680,
                                    "resize": "fit",
                                    "w": 556
                                },
                                "thumb": {
                                    "h": 150,
                                    "resize": "crop",
                                    "w": 150
                                }
                            },
                            "type": "photo",
                            "url": "https://t.co/ESM3Bp07Zp"
                        }
                    ],
                    "symbols": [],
                    "timestamps": [],
                    "urls": [],
                    "user_mentions": []
                },
                "favorites": 2813,
                "lang": "en",
                "media": {
                    "photo": [
                        {
                            "id": "1969054260626165761",
                            "media_url_https": "https://pbs.twimg.com/media/G1N8auQXkAEELh8.jpg",
                            "sizes": {
                                "h": 954,
                                "w": 780
                            }
                        }
                    ]
                },
                "quotes": 55,
                "replies": 155,
                "retweets": 169,
                "screen_name": "DavidKPiano",
                "source": "<a href=\"https://mobile.twitter.com\" rel=\"nofollow\">Twitter Web App</a>",
                "text": "If you're using Tailwind, don't sleep on child selectors. They clean up your styles and eliminate repetition.\n\nVibe coding agents aren't smart enough to do this.\n\n(if you're using CSS, keep scrolling) https://t.co/ESM3Bp07Zp",
                "tweet_id": "1969054758318051432",
                "type": "tweet",
                "user_info": {
                    "avatar": "https://pbs.twimg.com/profile_images/619677584805208064/RwwbnNpi_normal.jpg",
                    "cover_image": "https://pbs.twimg.com/profile_banners/992126114/1494576514",
                    "created_at": "Thu Dec 06 01:03:35 +0000 2012",
                    "description": "Making state machines at @statelyai · prev. @Microsoft · I play piano",
                    "favourites_count": 101962,
                    "followers_count": 74427,
                    "friends_count": 2654,
                    "location": "Orlando, FL",
                    "name": "David K 🎹",
                    "rest_id": "992126114",
                    "screen_name": "DavidKPiano",
                    "verified": true,
                    "verified_type": null
                },
                "views": "146671"
            },
            {
                "bookmarks": 1,
                "conversation_id": "1969111587463082441",
                "created_at": "Fri Sep 19 18:49:21 +0000 2025",
                "entities": {
                    "hashtags": [],
                    "media": [
                        {
                            "allow_download_status": {
                                "allow_download": true
                            },
                            "display_url": "pic.x.com/iafOHCUm6p",
                            "expanded_url": "https://x.com/CodeByNZ/status/1969111587463082441/photo/1",
                            "ext_media_availability": {
                                "status": "Available"
                            },
                            "features": {
                                "large": {
                                    "faces": []
                                },
                                "medium": {
                                    "faces": []
                                },
                                "orig": {
                                    "faces": []
                                },
                                "small": {
                                    "faces": []
                                }
                            },
                            "id_str": "1969111538540695553",
                            "indices": [
                                41,
                                64
                            ],
                            "media_key": "3_1969111538540695553",
                            "media_results": {
                                "result": {
                                    "media_key": "3_1969111538540695553"
                                }
                            },
                            "media_url_https": "https://pbs.twimg.com/media/G1OwgvHXUAEUrKh.jpg",
                            "original_info": {
                                "focus_rects": [
                                    {
                                        "h": 417,
                                        "w": 745,
                                        "x": 0,
                                        "y": 818
                                    },
                                    {
                                        "h": 745,
                                        "w": 745,
                                        "x": 0,
                                        "y": 579
                                    },
                                    {
                                        "h": 849,
                                        "w": 745,
                                        "x": 0,
                                        "y": 475
                                    },
                                    {
                                        "h": 1324,
                                        "w": 662,
                                        "x": 83,
                                        "y": 0
                                    },
                                    {
                                        "h": 1324,
                                        "w": 745,
                                        "x": 0,
                                        "y": 0
                                    }
                                ],
                                "height": 1324,
                                "width": 745
                            },
                            "sizes": {
                                "large": {
                                    "h": 1324,
                                    "resize": "fit",
                                    "w": 745
                                },
                                "medium": {
                                    "h": 1200,
                                    "resize": "fit",
                                    "w": 675
                                },
                                "small": {
                                    "h": 680,
                                    "resize": "fit",
                                    "w": 383
                                },
                                "thumb": {
                                    "h": 150,
                                    "resize": "crop",
                                    "w": 150
                                }
                            },
                            "type": "photo",
                            "url": "https://t.co/iafOHCUm6p"
                        }
                    ],
                    "symbols": [],
                    "timestamps": [],
                    "urls": [],
                    "user_mentions": []
                },
                "favorites": 20,
                "lang": "en",
                "media": {
                    "photo": [
                        {
                            "id": "1969111538540695553",
                            "media_url_https": "https://pbs.twimg.com/media/G1OwgvHXUAEUrKh.jpg",
                            "sizes": {
                                "h": 1200,
                                "w": 675
                            }
                        }
                    ]
                },
                "quotes": 0,
                "replies": 8,
                "retweets": 3,
                "screen_name": "CodeByNZ",
                "source": "<a href=\"http://twitter.com/download/iphone\" rel=\"nofollow\">Twitter for iPhone</a>",
                "text": "Vibe coding from 1-5am hits differently. https://t.co/iafOHCUm6p",
                "tweet_id": "1969111587463082441",
                "type": "tweet",
                "user_info": {
                    "avatar": "https://pbs.twimg.com/profile_images/1967010283286659072/GcZfcy9J_normal.jpg",
                    "cover_image": "https://pbs.twimg.com/profile_banners/1826956083866284032/1754816853",
                    "created_at": "Fri Aug 23 12:14:19 +0000 2024",
                    "description": "CS GRAD’25 • AI/ML • Web Dev • DSA • Mech. Engineer",
                    "favourites_count": 29079,
                    "followers_count": 4826,
                    "friends_count": 627,
                    "location": "127.0.0.1",
                    "name": "NZ ☄️",
                    "rest_id": "1826956083866284032",
                    "screen_name": "CodeByNZ",
                    "verified": true,
                    "verified_type": null
                },
                "views": "600"
            },
            {
                "bookmarks": 53,
                "conversation_id": "1968269664225829254",
                "created_at": "Wed Sep 17 11:03:51 +0000 2025",
                "entities": {
                    "hashtags": [],
                    "media": [
                        {
                            "display_url": "pic.x.com/vuqUFAGFHY",
                            "expanded_url": "https://x.com/dingyi/status/1968269664225829254/photo/1",
                            "ext_media_availability": {
                                "status": "Available"
                            },
                            "features": {
                                "large": {
                                    "faces": [
                                        {
                                            "h": 53,
                                            "w": 53,
                                            "x": 42,
                                            "y": 565
                                        }
                                    ]
                                },
                                "medium": {
                                    "faces": [
                                        {
                                            "h": 40,
                                            "w": 40,
                                            "x": 32,
                                            "y": 434
                                        }
                                    ]
                                },
                                "orig": {
                                    "faces": [
                                        {
                                            "h": 53,
                                            "w": 53,
                                            "x": 42,
                                            "y": 565
                                        }
                                    ]
                                },
                                "small": {
                                    "faces": [
                                        {
                                            "h": 23,
                                            "w": 23,
                                            "x": 18,
                                            "y": 245
                                        }
                                    ]
                                }
                            },
                            "id_str": "1968269547536015360",
                            "indices": [
                                22,
                                45
                            ],
                            "media_key": "3_1968269547536015360",
                            "media_results": {
                                "result": {
                                    "media_key": "3_1968269547536015360"
                                }
                            },
                            "media_url_https": "https://pbs.twimg.com/media/G1CyuaMaYAAifci.jpg",
                            "original_info": {
                                "focus_rects": [
                                    {
                                        "h": 784,
                                        "w": 1400,
                                        "x": 0,
                                        "y": 193
                                    },
                                    {
                                        "h": 1400,
                                        "w": 1400,
                                        "x": 0,
                                        "y": 0
                                    },
                                    {
                                        "h": 1562,
                                        "w": 1370,
                                        "x": 0,
                                        "y": 0
                                    },
                                    {
                                        "h": 1562,
                                        "w": 781,
                                        "x": 0,
                                        "y": 0
                                    },
                                    {
                                        "h": 1562,
                                        "w": 1400,
                                        "x": 0,
                                        "y": 0
                                    }
                                ],
                                "height": 1562,
                                "width": 1400
                            },
                            "sizes": {
                                "large": {
                                    "h": 1562,
                                    "resize": "fit",
                                    "w": 1400
                                },
                                "medium": {
                                    "h": 1200,
                                    "resize": "fit",
                                    "w": 1076
                                },
                                "small": {
                                    "h": 680,
                                    "resize": "fit",
                                    "w": 609
                                },
                                "thumb": {
                                    "h": 150,
                                    "resize": "crop",
                                    "w": 150
                                }
                            },
                            "type": "photo",
                            "url": "https://t.co/vuqUFAGFHY"
                        }
                    ],
                    "symbols": [],
                    "timestamps": [],
                    "urls": [],
                    "user_mentions": []
                },
                "favorites": 236,
                "lang": "zh",
                "media": {
                    "photo": [
                        {
                            "id": "1968269547536015360",
                            "media_url_https": "https://pbs.twimg.com/media/G1CyuaMaYAAifci.jpg",
                            "sizes": {
                                "h": 1200,
                                "w": 1076
                            }
                        }
                    ]
                },
                "quotes": 2,
                "replies": 16,
                "retweets": 24,
                "screen_name": "dingyi",
                "source": "<a href=\"https://mobile.twitter.com\" rel=\"nofollow\">Twitter Web App</a>",
                "text": "笑死，当前 vibe coding 现状。 https://t.co/vuqUFAGFHY",
                "tweet_id": "1968269664225829254",
                "type": "tweet",
                "user_info": {
                    "avatar": "https://pbs.twimg.com/profile_images/1961774857223630848/YOjEFAE0_normal.jpg",
                    "cover_image": "https://pbs.twimg.com/profile_banners/50683/1582434442",
                    "created_at": "Fri Dec 08 15:10:12 +0000 2006",
                    "description": "Prev: Bewater, Mask, OPPO, 36Kr...\nDesign Newsletter ‣ https://t.co/q1JG1yCzdb\nDesign Engineer News ‣ https://t.co/uHtq1Z3Kus\nPromote your product: dingyi@me.com",
                    "favourites_count": 4073,
                    "followers_count": 164192,
                    "friends_count": 4607,
                    "location": " Remote",
                    "name": "ding.one",
                    "rest_id": "50683",
                    "screen_name": "dingyi",
                    "verified": true,
                    "verified_type": null
                },
                "views": "45185"
            },
            {
                "bookmarks": 1017,
                "conversation_id": "1961382857349472578",
                "created_at": "Fri Aug 29 10:58:08 +0000 2025",
                "entities": {
                    "hashtags": [],
                    "media": [
                        {
                            "display_url": "pic.x.com/NfZlNN3JuE",
                            "expanded_url": "https://x.com/Parul_Gautam7/status/1961382857349472578/photo/1",
                            "ext_media_availability": {
                                "status": "Available"
                            },
                            "features": {
                                "large": {
                                    "faces": [
                                        {
                                            "h": 93,
                                            "w": 93,
                                            "x": 52,
                                            "y": 64
                                        },
                                        {
                                            "h": 113,
                                            "w": 113,
                                            "x": 48,
                                            "y": 408
                                        }
                                    ]
                                },
                                "medium": {
                                    "faces": [
                                        {
                                            "h": 93,
                                            "w": 93,
                                            "x": 52,
                                            "y": 64
                                        },
                                        {
                                            "h": 113,
                                            "w": 113,
                                            "x": 48,
                                            "y": 408
                                        }
                                    ]
                                },
                                "orig": {
                                    "faces": [
                                        {
                                            "h": 93,
                                            "w": 93,
                                            "x": 52,
                                            "y": 64
                                        },
                                        {
                                            "h": 113,
                                            "w": 113,
                                            "x": 48,
                                            "y": 408
                                        }
                                    ]
                                },
                                "small": {
                                    "faces": [
                                        {
                                            "h": 65,
                                            "w": 65,
                                            "x": 36,
                                            "y": 44
                                        },
                                        {
                                            "h": 79,
                                            "w": 79,
                                            "x": 33,
                                            "y": 285
                                        }
                                    ]
                                }
                            },
                            "id_str": "1961382853947920386",
                            "indices": [
                                172,
                                195
                            ],
                            "media_key": "3_1961382853947920386",
                            "media_results": {
                                "result": {
                                    "media_key": "3_1961382853947920386"
                                }
                            },
                            "media_url_https": "https://pbs.twimg.com/media/Gzg7UFYbkAIPQme.jpg",
                            "original_info": {
                                "focus_rects": [
                                    {
                                        "h": 544,
                                        "w": 972,
                                        "x": 0,
                                        "y": 171
                                    },
                                    {
                                        "h": 715,
                                        "w": 715,
                                        "x": 153,
                                        "y": 0
                                    },
                                    {
                                        "h": 715,
                                        "w": 627,
                                        "x": 197,
                                        "y": 0
                                    },
                                    {
                                        "h": 715,
                                        "w": 358,
                                        "x": 331,
                                        "y": 0
                                    },
                                    {
                                        "h": 715,
                                        "w": 972,
                                        "x": 0,
                                        "y": 0
                                    }
                                ],
                                "height": 715,
                                "width": 972
                            },
                            "sizes": {
                                "large": {
                                    "h": 715,
                                    "resize": "fit",
                                    "w": 972
                                },
                                "medium": {
                                    "h": 715,
                                    "resize": "fit",
                                    "w": 972
                                },
                                "small": {
                                    "h": 500,
                                    "resize": "fit",
                                    "w": 680
                                },
                                "thumb": {
                                    "h": 150,
                                    "resize": "crop",
                                    "w": 150
                                }
                            },
                            "type": "photo",
                            "url": "https://t.co/NfZlNN3JuE"
                        }
                    ],
                    "symbols": [],
                    "timestamps": [],
                    "urls": [],
                    "user_mentions": []
                },
                "favorites": 791,
                "lang": "en",
                "media": {
                    "photo": [
                        {
                            "id": "1961382853947920386",
                            "media_url_https": "https://pbs.twimg.com/media/Gzg7UFYbkAIPQme.jpg",
                            "sizes": {
                                "h": 715,
                                "w": 972
                            }
                        }
                    ]
                },
                "quotes": 2,
                "replies": 126,
                "retweets": 81,
                "screen_name": "Parul_Gautam7",
                "source": "<a href=\"https://typefully.com/\" rel=\"nofollow\">Typefully</a>",
                "text": "Think coding is complicated?\n\nThink again.\n\nVibe coding flips the script, build AI agents with just your words and\nwatch automation run wild.\n\nNo tech skills? No problem!! https://t.co/NfZlNN3JuE",
                "tweet_id": "1961382857349472578",
                "type": "tweet",
                "user_info": {
                    "avatar": "https://pbs.twimg.com/profile_images/1944252716730961920/QA0TZtbW_normal.jpg",
                    "cover_image": "https://pbs.twimg.com/profile_banners/1664959099744964608/1736913361",
                    "created_at": "Sat Jun 03 11:36:26 +0000 2023",
                    "description": "Sharing Insights on AI, Tech, Free Tools & Free Resources.📩 parul.gautam28feb@gmail.com",
                    "favourites_count": 89919,
                    "followers_count": 86443,
                    "friends_count": 1514,
                    "location": "DM for Collaboration ",
                    "name": "Parul Gautam",
                    "rest_id": "1664959099744964608",
                    "screen_name": "Parul_Gautam7",
                    "verified": true,
                    "verified_type": null
                },
                "views": "600475"
            },
            {
                "bookmarks": 3593,
                "conversation_id": "1966804126471233599",
                "created_at": "Sat Sep 13 10:00:19 +0000 2025",
                "entities": {
                    "hashtags": [],
                    "symbols": [],
                    "urls": [
                        {
                            "display_url": "github.com/ByteByteGoHq/s…",
                            "expanded_url": "https://github.com/ByteByteGoHq/system-design-101",
                            "indices": [
                                212,
                                235
                            ],
                            "url": "https://t.co/QWbzAJGOlD"
                        },
                        {
                            "display_url": "bytebytego.com/guides/",
                            "expanded_url": "https://bytebytego.com/guides/",
                            "indices": [
                                266,
                                289
                            ],
                            "url": "https://t.co/XQRFR4TNyF"
                        },
                        {
                            "display_url": "youtu.be/dU7GwCOgvNY",
                            "expanded_url": "https://youtu.be/dU7GwCOgvNY",
                            "indices": [
                                339,
                                362
                            ],
                            "url": "https://t.co/82NqGGsXzv"
                        },
                        {
                            "display_url": "developer.mozilla.org/en-US/docs/Web…",
                            "expanded_url": "https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview",
                            "indices": [
                                395,
                                418
                            ],
                            "url": "https://t.co/Vv0WskzyQX"
                        },
                        {
                            "display_url": "developer.mozilla.org/en-US/docs/Web…",
                            "expanded_url": "https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods",
                            "indices": [
                                444,
                                467
                            ],
                            "url": "https://t.co/MVAaqepEe3"
                        },
                        {
                            "display_url": "youtu.be/2YIgGdUtbXM?si…",
                            "expanded_url": "https://youtu.be/2YIgGdUtbXM?si=84ZJz_gfwl35ul2f",
                            "indices": [
                                534,
                                557
                            ],
                            "url": "https://t.co/81a1hW56h5"
                        },
                        {
                            "display_url": "youtu.be/wIyHSOugGGw?si…",
                            "expanded_url": "https://youtu.be/wIyHSOugGGw?si=gaIJAbg7WPrntYDu",
                            "indices": [
                                614,
                                637
                            ],
                            "url": "https://t.co/QBocDlBXPF"
                        },
                        {
                            "display_url": "youtu.be/ahCwqrYpIuM?si…",
                            "expanded_url": "https://youtu.be/ahCwqrYpIuM?si=g5lnCJYOiit7Ygu7",
                            "indices": [
                                674,
                                697
                            ],
                            "url": "https://t.co/lMMjHjpVHX"
                        },
                        {
                            "display_url": "developer.mozilla.org/en-US/docs/Web…",
                            "expanded_url": "https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP",
                            "indices": [
                                723,
                                746
                            ],
                            "url": "https://t.co/YmKsma2ZEz"
                        },
                        {
                            "display_url": "owasp.org/www-project-to…",
                            "expanded_url": "https://owasp.org/www-project-top-ten/",
                            "indices": [
                                764,
                                787
                            ],
                            "url": "https://t.co/kgJpbaX9Rq"
                        },
                        {
                            "display_url": "docs.lovable.dev/introduction/w…",
                            "expanded_url": "https://docs.lovable.dev/introduction/welcome",
                            "indices": [
                                821,
                                844
                            ],
                            "url": "https://t.co/NeeiVPcAkr"
                        },
                        {
                            "display_url": "youtu.be/DaXQ5L7r7Lg?si…",
                            "expanded_url": "https://youtu.be/DaXQ5L7r7Lg?si=z0Kb4Ph1_ImOSsmO",
                            "indices": [
                                878,
                                901
                            ],
                            "url": "https://t.co/uvMQ9AZMbr"
                        },
                        {
                            "display_url": "youtu.be/AURnISajubk?si…",
                            "expanded_url": "https://youtu.be/AURnISajubk?si=BT1rR7eVjRf3eVS3",
                            "indices": [
                                922,
                                945
                            ],
                            "url": "https://t.co/NdxsCn1HAx"
                        },
                        {
                            "display_url": "clerk.com/docs/integrati…",
                            "expanded_url": "https://clerk.com/docs/integrations/databases/supabase",
                            "indices": [
                                987,
                                1010
                            ],
                            "url": "https://t.co/zINKiUA90E"
                        },
                        {
                            "display_url": "productcompass.pm/p/openai-how-t…",
                            "expanded_url": "https://www.productcompass.pm/p/openai-how-to-build-ai-product-strategy",
                            "indices": [
                                1134,
                                1157
                            ],
                            "url": "https://t.co/7G2mNWEK55"
                        },
                        {
                            "display_url": "productcompass.pm/p/prompting-te…",
                            "expanded_url": "https://www.productcompass.pm/p/prompting-techniques",
                            "indices": [
                                1186,
                                1209
                            ],
                            "url": "https://t.co/5naH5eJYfn"
                        },
                        {
                            "display_url": "productcompass.pm/p/ai-evals",
                            "expanded_url": "https://www.productcompass.pm/p/ai-evals",
                            "indices": [
                                1223,
                                1246
                            ],
                            "url": "https://t.co/PrYPqKlQW5"
                        },
                        {
                            "display_url": "productcompass.pm/p/evaluating-a…",
                            "expanded_url": "https://www.productcompass.pm/p/evaluating-ai-products-error-analysis",
                            "indices": [
                                1266,
                                1289
                            ],
                            "url": "https://t.co/5VEU03Grfv"
                        },
                        {
                            "display_url": "productcompass.pm/p/context-engi…",
                            "expanded_url": "https://www.productcompass.pm/p/context-engineering",
                            "indices": [
                                1325,
                                1348
                            ],
                            "url": "https://t.co/SrIRaIJMC5"
                        },
                        {
                            "display_url": "productcompass.pm/p/ai-agent-arc…",
                            "expanded_url": "https://www.productcompass.pm/p/ai-agent-architectures",
                            "indices": [
                                1376,
                                1399
                            ],
                            "url": "https://t.co/VzBCHMlNhC"
                        },
                        {
                            "display_url": "productcompass.pm/p/penetration-…",
                            "expanded_url": "https://www.productcompass.pm/p/penetration-testing-performance-testing-prompts",
                            "indices": [
                                1449,
                                1472
                            ],
                            "url": "https://t.co/E6Zo5EZglP"
                        },
                        {
                            "display_url": "productcompass.pm/subscribe",
                            "expanded_url": "https://www.productcompass.pm/subscribe",
                            "indices": [
                                1556,
                                1579
                            ],
                            "url": "https://t.co/nzGyBEGcaZ"
                        },
                        {
                            "display_url": "productcompass.pm/p/llm-api-fram…",
                            "expanded_url": "https://www.productcompass.pm/p/llm-api-frameworks-examples",
                            "indices": [
                                1668,
                                1691
                            ],
                            "url": "https://t.co/gkfYZmSRyr"
                        },
                        {
                            "display_url": "productcompass.pm/p/how-to-build…",
                            "expanded_url": "https://www.productcompass.pm/p/how-to-build-a-rag-chatbot",
                            "indices": [
                                1708,
                                1731
                            ],
                            "url": "https://t.co/TBlNlAiD3q"
                        },
                        {
                            "display_url": "productcompass.pm/p/n8n-mcp-serv…",
                            "expanded_url": "https://www.productcompass.pm/p/n8n-mcp-servers-uv",
                            "indices": [
                                1748,
                                1771
                            ],
                            "url": "https://t.co/LC7Z55QeAJ"
                        },
                        {
                            "display_url": "productcompass.pm/p/multi-agent-…",
                            "expanded_url": "https://www.productcompass.pm/p/multi-agent-research-system",
                            "indices": [
                                1804,
                                1827
                            ],
                            "url": "https://t.co/nxHtcwXh2F"
                        },
                        {
                            "display_url": "productcompass.pm/p/lovable-bran…",
                            "expanded_url": "https://www.productcompass.pm/p/lovable-branching",
                            "indices": [
                                1855,
                                1878
                            ],
                            "url": "https://t.co/d3o9ho6rp6"
                        },
                        {
                            "display_url": "productcompass.pm/p/full-stack-a…",
                            "expanded_url": "https://www.productcompass.pm/p/full-stack-app-with-lovable",
                            "indices": [
                                1921,
                                1944
                            ],
                            "url": "https://t.co/70gg816gum"
                        }
                    ],
                    "user_mentions": []
                },
                "favorites": 2504,
                "lang": "en",
                "media": {
                    "photo": [
                        {
                            "id": "1966803724451356672",
                            "media_url_https": "https://pbs.twimg.com/media/G0t9kRrWoAAWgXZ.jpg",
                            "sizes": {
                                "h": 1200,
                                "w": 960
                            }
                        }
                    ]
                },
                "quotes": 18,
                "replies": 46,
                "retweets": 482,
                "screen_name": "PawelHuryn",
                "source": "<a href=\"https://mobile.twitter.com\" rel=\"nofollow\">Twitter Web App</a>",
                "text": "Vibe coding won't save your career.\n\nThose, who want to control AI must understand engineering.\n\nAnd it’s not rocket science.\n\nThe best free resources to get started:\n\n- System Design 101 by ByteByteGo (GitHub): https://t.co/QWbzAJGOlD\n\n- Engineering Visual Guides: https://t.co/XQRFR4TNyF\n\n- Become a Supabase Pro in 1.5 Hours (1:26:39): https://t.co/82NqGGsXzv\n\n- Overview of HTTP by Mozilla: https://t.co/Vv0WskzyQX\n\n- HTTP Request Methods: https://t.co/MVAaqepEe3\n\n- The most important concepts of Node.js and Express.js (17:09): https://t.co/81a1hW56h5\n\n- Every React Concept Explained in 12 Minutes (11:52): https://t.co/QBocDlBXPF\n\n- TypeScript - The Basics (12:00): https://t.co/lMMjHjpVHX\n\n- CSP Guide by Mozilla: https://t.co/YmKsma2ZEz\n\n- OWASP Top 10: https://t.co/kgJpbaX9Rq\n\n- Getting Started with Lovable: https://t.co/NeeiVPcAkr\n\n- Replit AI Agent, Full Course: https://t.co/uvMQ9AZMbr\n\n- n8n Masterclass: https://t.co/NdxsCn1HAx\n\n- How to Integrate Supabase with Clerk: https://t.co/zINKiUA90E\n\n------------\n\nGuides for those building AI-powered products:\n\n- How To Build, Deploy, And Scale Your AI Product Strategy: https://t.co/7G2mNWEK55\n\n- 14 Prompting Techniques: https://t.co/5naH5eJYfn\n\n- AI Evals: https://t.co/PrYPqKlQW5\n\n- Error Analysis: https://t.co/5VEU03Grfv\n\n- A Guide to Context Engineering: https://t.co/SrIRaIJMC5\n\n- AI Agent Architectures: https://t.co/VzBCHMlNhC\n\n- 17 Penetration & Performance Testing Prompts: https://t.co/E6Zo5EZglP\n\n- 3-Layers Distribution Framework To Win Market Share: Subscribe to get notified: https://t.co/nzGyBEGcaZ\n\n------------\n\nFinally, learn by doing:\n(no coding, understanding tech)\n\n- LLM Chatbot: https://t.co/gkfYZmSRyr\n\n- RAG Chatbot: https://t.co/TBlNlAiD3q\n\n- Voice Agent: https://t.co/LC7Z55QeAJ\n\n- Multi-Agent Research System: https://t.co/nxHtcwXh2F\n\n- Separate DEV/TEST/PROD: https://t.co/d3o9ho6rp6\n\n- Full-Stack App with Lovable (2:00:00): https://t.co/70gg816gum\n\n------------\n\n[Bonus] My favorite tools:\n\n- Database: Supabase\n\n- Vector store: Pinecone\n\n- Coding agents: Lovable (easiest), Replit, Cursor (most advanced)\n\n- Hosting: Netlify, Vercel\n\n- Authentication: Clerk\n\n- Hardening: Cloudflare\n\n- Transactional emails (avoid SPAM): Postmark\n\n- SEO for SPA apps: Prerender\n\n- Cache: Redis + Netlify\n\n- Storage: S3\n\n- Analytics: Clarity, PostHog\n\n- Logging: Logtail\n\n- Metrics: Grafana\n\n- Feature flagging: GrowthBook\n\n- System status: Uptimerobot\n\n- Payments: Stripe\n\n- Agentic workflows: n8n (easiest), LangChain (most advanced)\n\n- Evals off-the-shelf: LangSmith\n\n------------\n\nWhat did I forget?",
                "tweet_id": "1966804126471233599",
                "type": "tweet",
                "user_info": {
                    "avatar": "https://pbs.twimg.com/profile_images/1797200367500787712/zo1WQz0D_normal.jpg",
                    "cover_image": "https://pbs.twimg.com/profile_banners/1459767830623178755/1748026888",
                    "created_at": "Sun Nov 14 06:19:25 +0000 2021",
                    "description": "AI & Product Management | Founder, Author @ The Product Compass Newsletter | Join 115,000+ PMs: https://t.co/WYKbT0gY7S",
                    "favourites_count": 2985,
                    "followers_count": 27847,
                    "friends_count": 311,
                    "location": "Newsletter: Join 110K+ PMs →",
                    "name": "Paweł Huryn",
                    "rest_id": "1459767830623178755",
                    "screen_name": "PawelHuryn",
                    "verified": true,
                    "verified_type": null
                },
                "views": "170867"
            },
            {
                "bookmarks": 172,
                "conversation_id": "1966742007990391115",
                "created_at": "Sat Sep 13 05:53:29 +0000 2025",
                "entities": {
                    "hashtags": [],
                    "media": [
                        {
                            "allow_download_status": {
                                "allow_download": true
                            },
                            "display_url": "pic.x.com/HXwGLq0tnZ",
                            "expanded_url": "https://x.com/ewind_dev/status/1966742007990391115/photo/1",
                            "ext_media_availability": {
                                "status": "Available"
                            },
                            "features": {
                                "large": {
                                    "faces": []
                                },
                                "medium": {
                                    "faces": []
                                },
                                "orig": {
                                    "faces": []
                                },
                                "small": {
                                    "faces": []
                                }
                            },
                            "id_str": "1966741998196723712",
                            "indices": [
                                73,
                                96
                            ],
                            "media_key": "3_1966741998196723712",
                            "media_results": {
                                "result": {
                                    "media_key": "3_1966741998196723712"
                                }
                            },
                            "media_url_https": "https://pbs.twimg.com/media/G0tFbVdbkAAXz2g.jpg",
                            "original_info": {
                                "focus_rects": [
                                    {
                                        "h": 722,
                                        "w": 1290,
                                        "x": 0,
                                        "y": 576
                                    },
                                    {
                                        "h": 1290,
                                        "w": 1290,
                                        "x": 0,
                                        "y": 292
                                    },
                                    {
                                        "h": 1471,
                                        "w": 1290,
                                        "x": 0,
                                        "y": 202
                                    },
                                    {
                                        "h": 1785,
                                        "w": 893,
                                        "x": 0,
                                        "y": 0
                                    },
                                    {
                                        "h": 1785,
                                        "w": 1290,
                                        "x": 0,
                                        "y": 0
                                    }
                                ],
                                "height": 1785,
                                "width": 1290
                            },
                            "sizes": {
                                "large": {
                                    "h": 1785,
                                    "resize": "fit",
                                    "w": 1290
                                },
                                "medium": {
                                    "h": 1200,
                                    "resize": "fit",
                                    "w": 867
                                },
                                "small": {
                                    "h": 680,
                                    "resize": "fit",
                                    "w": 491
                                },
                                "thumb": {
                                    "h": 150,
                                    "resize": "crop",
                                    "w": 150
                                }
                            },
                            "type": "photo",
                            "url": "https://t.co/HXwGLq0tnZ"
                        },
                        {
                            "allow_download_status": {
                                "allow_download": true
                            },
                            "display_url": "pic.x.com/HXwGLq0tnZ",
                            "expanded_url": "https://x.com/ewind_dev/status/1966742007990391115/photo/1",
                            "ext_media_availability": {
                                "status": "Available"
                            },
                            "features": {
                                "large": {
                                    "faces": [
                                        {
                                            "h": 46,
                                            "w": 46,
                                            "x": 73,
                                            "y": 609
                                        }
                                    ]
                                },
                                "medium": {
                                    "faces": [
                                        {
                                            "h": 42,
                                            "w": 42,
                                            "x": 67,
                                            "y": 566
                                        }
                                    ]
                                },
                                "orig": {
                                    "faces": [
                                        {
                                            "h": 46,
                                            "w": 46,
                                            "x": 73,
                                            "y": 609
                                        }
                                    ]
                                },
                                "small": {
                                    "faces": [
                                        {
                                            "h": 24,
                                            "w": 24,
                                            "x": 38,
                                            "y": 321
                                        }
                                    ]
                                }
                            },
                            "id_str": "1966741998150578176",
                            "indices": [
                                73,
                                96
                            ],
                            "media_key": "3_1966741998150578176",
                            "media_results": {
                                "result": {
                                    "media_key": "3_1966741998150578176"
                                }
                            },
                            "media_url_https": "https://pbs.twimg.com/media/G0tFbVSbcAAFXxP.jpg",
                            "original_info": {
                                "focus_rects": [
                                    {
                                        "h": 722,
                                        "w": 1290,
                                        "x": 0,
                                        "y": 144
                                    },
                                    {
                                        "h": 866,
                                        "w": 866,
                                        "x": 0,
                                        "y": 0
                                    },
                                    {
                                        "h": 866,
                                        "w": 760,
                                        "x": 38,
                                        "y": 0
                                    },
                                    {
                                        "h": 866,
                                        "w": 433,
                                        "x": 202,
                                        "y": 0
                                    },
                                    {
                                        "h": 866,
                                        "w": 1290,
                                        "x": 0,
                                        "y": 0
                                    }
                                ],
                                "height": 866,
                                "width": 1290
                            },
                            "sizes": {
                                "large": {
                                    "h": 866,
                                    "resize": "fit",
                                    "w": 1290
                                },
                                "medium": {
                                    "h": 806,
                                    "resize": "fit",
                                    "w": 1200
                                },
                                "small": {
                                    "h": 456,
                                    "resize": "fit",
                                    "w": 680
                                },
                                "thumb": {
                                    "h": 150,
                                    "resize": "crop",
                                    "w": 150
                                }
                            },
                            "type": "photo",
                            "url": "https://t.co/HXwGLq0tnZ"
                        }
                    ],
                    "symbols": [],
                    "timestamps": [],
                    "urls": [],
                    "user_mentions": []
                },
                "favorites": 322,
                "lang": "zh",
                "media": {
                    "photo": [
                        {
                            "id": "1966741998196723712",
                            "media_url_https": "https://pbs.twimg.com/media/G0tFbVdbkAAXz2g.jpg",
                            "sizes": {
                                "h": 1200,
                                "w": 867
                            }
                        },
                        {
                            "id": "1966741998150578176",
                            "media_url_https": "https://pbs.twimg.com/media/G0tFbVSbcAAFXxP.jpg",
                            "sizes": {
                                "h": 806,
                                "w": 1200
                            }
                        }
                    ]
                },
                "quotes": 8,
                "replies": 23,
                "retweets": 24,
                "screen_name": "ewind_dev",
                "source": "<a href=\"http://twitter.com/download/iphone\" rel=\"nofollow\">Twitter for iPhone</a>",
                "text": "现在重度 vibe coding 写大段微操 prompt，会有一种林副统帅的排兵布阵感 🔥\n\n“claude 你记一下，我做如下部署调整……” https://t.co/HXwGLq0tnZ",
                "tweet_id": "1966742007990391115",
                "type": "tweet",
                "user_info": {
                    "avatar": "https://pbs.twimg.com/profile_images/1949275362262913024/r3t_A4R2_normal.jpg",
                    "cover_image": "https://pbs.twimg.com/profile_banners/1265957219612258307/1592037805",
                    "created_at": "Thu May 28 10:45:06 +0000 2020",
                    "description": "building design agent @lovart_ai / ex-cofounder @AffineOfficial / created https://t.co/QKc9j3nHVu / aka 雪碧",
                    "favourites_count": 3242,
                    "followers_count": 8012,
                    "friends_count": 985,
                    "location": "Singapore",
                    "name": "Yifeng Wang",
                    "rest_id": "1265957219612258307",
                    "screen_name": "ewind_dev",
                    "verified": false,
                    "verified_type": null
                },
                "views": "59219"
            },
            {
                "bookmarks": 152,
                "conversation_id": "1966780309023649837",
                "created_at": "Sat Sep 13 08:25:41 +0000 2025",
                "entities": {
                    "hashtags": [
                        {
                            "indices": [
                                0,
                                11
                            ],
                            "text": "vibecoding"
                        }
                    ],
                    "media": [
                        {
                            "display_url": "pic.x.com/dLcuWQTvsa",
                            "expanded_url": "https://x.com/ProbiusOfficial/status/1966780309023649837/photo/1",
                            "ext_media_availability": {
                                "status": "Available"
                            },
                            "features": {
                                "large": {
                                    "faces": []
                                },
                                "medium": {
                                    "faces": []
                                },
                                "orig": {
                                    "faces": []
                                },
                                "small": {
                                    "faces": []
                                }
                            },
                            "id_str": "1966780293177896961",
                            "indices": [
                                12,
                                35
                            ],
                            "media_key": "3_1966780293177896961",
                            "media_results": {
                                "result": {
                                    "media_key": "3_1966780293177896961"
                                }
                            },
                            "media_url_https": "https://pbs.twimg.com/media/G0toQZYbcAEKy7A.jpg",
                            "original_info": {
                                "focus_rects": [
                                    {
                                        "h": 436,
                                        "w": 779,
                                        "x": 0,
                                        "y": 37
                                    },
                                    {
                                        "h": 779,
                                        "w": 779,
                                        "x": 0,
                                        "y": 0
                                    },
                                    {
                                        "h": 888,
                                        "w": 779,
                                        "x": 0,
                                        "y": 0
                                    },
                                    {
                                        "h": 1558,
                                        "w": 779,
                                        "x": 0,
                                        "y": 0
                                    },
                                    {
                                        "h": 2048,
                                        "w": 779,
                                        "x": 0,
                                        "y": 0
                                    }
                                ],
                                "height": 2048,
                                "width": 779
                            },
                            "sizes": {
                                "large": {
                                    "h": 2048,
                                    "resize": "fit",
                                    "w": 779
                                },
                                "medium": {
                                    "h": 1200,
                                    "resize": "fit",
                                    "w": 456
                                },
                                "small": {
                                    "h": 680,
                                    "resize": "fit",
                                    "w": 259
                                },
                                "thumb": {
                                    "h": 150,
                                    "resize": "crop",
                                    "w": 150
                                }
                            },
                            "type": "photo",
                            "url": "https://t.co/dLcuWQTvsa"
                        }
                    ],
                    "symbols": [],
                    "timestamps": [],
                    "urls": [],
                    "user_mentions": []
                },
                "favorites": 628,
                "lang": "qme",
                "media": {
                    "photo": [
                        {
                            "id": "1966780293177896961",
                            "media_url_https": "https://pbs.twimg.com/media/G0toQZYbcAEKy7A.jpg",
                            "sizes": {
                                "h": 1200,
                                "w": 456
                            }
                        }
                    ]
                },
                "quotes": 24,
                "replies": 44,
                "retweets": 63,
                "screen_name": "ProbiusOfficial",
                "source": "<a href=\"http://twitter.com/download/android\" rel=\"nofollow\">Twitter for Android</a>",
                "text": "#vibecoding https://t.co/dLcuWQTvsa",
                "tweet_id": "1966780309023649837",
                "type": "tweet",
                "user_info": {
                    "avatar": "https://pbs.twimg.com/profile_images/1679467786962354183/QnCyIzju_normal.jpg",
                    "cover_image": "https://pbs.twimg.com/profile_banners/1581738468547301376/1690009878",
                    "created_at": "Sun Oct 16 20:07:43 +0000 2022",
                    "description": "founder of @cyclens_tech | CTF教程 - HelloCTF: https://t.co/qIGhtUfXk2",
                    "favourites_count": 13739,
                    "followers_count": 7779,
                    "friends_count": 483,
                    "location": "Koprulu Sector Aiur",
                    "name": "探姬 | Hello-CTF 🚩",
                    "rest_id": "1581738468547301376",
                    "screen_name": "ProbiusOfficial",
                    "verified": false,
                    "verified_type": null
                },
                "views": "87237"
            },
            {
                "bookmarks": 4,
                "conversation_id": "1969034839052423192",
                "created_at": "Fri Sep 19 13:44:23 +0000 2025",
                "entities": {
                    "hashtags": [],
                    "media": [
                        {
                            "display_url": "pic.x.com/hB2lc2rlQo",
                            "expanded_url": "https://x.com/yarotheslav/status/1969034839052423192/photo/1",
                            "ext_media_availability": {
                                "status": "Available"
                            },
                            "features": {
                                "large": {
                                    "faces": [
                                        {
                                            "h": 160,
                                            "w": 160,
                                            "x": 1796,
                                            "y": 832
                                        }
                                    ]
                                },
                                "medium": {
                                    "faces": [
                                        {
                                            "h": 93,
                                            "w": 93,
                                            "x": 1052,
                                            "y": 487
                                        }
                                    ]
                                },
                                "orig": {
                                    "faces": [
                                        {
                                            "h": 160,
                                            "w": 160,
                                            "x": 1796,
                                            "y": 832
                                        }
                                    ]
                                },
                                "small": {
                                    "faces": [
                                        {
                                            "h": 53,
                                            "w": 53,
                                            "x": 596,
                                            "y": 276
                                        }
                                    ]
                                }
                            },
                            "id_str": "1969034826565967872",
                            "indices": [
                                29,
                                52
                            ],
                            "media_key": "3_1969034826565967872",
                            "media_results": {
                                "result": {
                                    "media_key": "3_1969034826565967872"
                                }
                            },
                            "media_url_https": "https://pbs.twimg.com/media/G1NqvgvWYAA2B-5.jpg",
                            "original_info": {
                                "focus_rects": [
                                    {
                                        "h": 1147,
                                        "w": 2048,
                                        "x": 0,
                                        "y": 389
                                    },
                                    {
                                        "h": 1536,
                                        "w": 1536,
                                        "x": 0,
                                        "y": 0
                                    },
                                    {
                                        "h": 1536,
                                        "w": 1347,
                                        "x": 0,
                                        "y": 0
                                    },
                                    {
                                        "h": 1536,
                                        "w": 768,
                                        "x": 0,
                                        "y": 0
                                    },
                                    {
                                        "h": 1536,
                                        "w": 2048,
                                        "x": 0,
                                        "y": 0
                                    }
                                ],
                                "height": 1536,
                                "width": 2048
                            },
                            "sizes": {
                                "large": {
                                    "h": 1536,
                                    "resize": "fit",
                                    "w": 2048
                                },
                                "medium": {
                                    "h": 900,
                                    "resize": "fit",
                                    "w": 1200
                                },
                                "small": {
                                    "h": 510,
                                    "resize": "fit",
                                    "w": 680
                                },
                                "thumb": {
                                    "h": 150,
                                    "resize": "crop",
                                    "w": 150
                                }
                            },
                            "type": "photo",
                            "url": "https://t.co/hB2lc2rlQo"
                        }
                    ],
                    "symbols": [],
                    "timestamps": [],
                    "urls": [],
                    "user_mentions": []
                },
                "favorites": 26,
                "lang": "en",
                "media": {
                    "photo": [
                        {
                            "id": "1969034826565967872",
                            "media_url_https": "https://pbs.twimg.com/media/G1NqvgvWYAA2B-5.jpg",
                            "sizes": {
                                "h": 900,
                                "w": 1200
                            }
                        }
                    ]
                },
                "quotes": 0,
                "replies": 0,
                "retweets": 5,
                "screen_name": "yarotheslav",
                "source": "<a href=\"http://twitter.com/download/iphone\" rel=\"nofollow\">Twitter for iPhone</a>",
                "text": "Slot machines vs vibe coding https://t.co/hB2lc2rlQo",
                "tweet_id": "1969034839052423192",
                "type": "tweet",
                "user_info": {
                    "avatar": "https://pbs.twimg.com/profile_images/1659849327664136195/wlRIZcD6_normal.jpg",
                    "cover_image": "https://pbs.twimg.com/profile_banners/4820583815/1657369920",
                    "created_at": "Sun Jan 17 09:19:03 +0000 2016",
                    "description": "🦸‍♂️ https://t.co/IUN7g9XvrV 🤔 https://t.co/9K97Bt101n 🎙️ https://t.co/u5jSOCs7yK",
                    "favourites_count": 24178,
                    "followers_count": 3558,
                    "friends_count": 2363,
                    "location": "Ukraine, Chernihiv",
                    "name": "Yaroslav Shmarov",
                    "rest_id": "4820583815",
                    "screen_name": "yarotheslav",
                    "verified": true,
                    "verified_type": null
                },
                "views": "1294"
            },
            {
                "bookmarks": 9,
                "conversation_id": "1968339805731013021",
                "created_at": "Wed Sep 17 15:42:34 +0000 2025",
                "entities": {
                    "hashtags": [],
                    "media": [
                        {
                            "additional_media_info": {
                                "monetizable": false,
                                "source_user": {
                                    "user_results": {
                                        "result": {
                                            "__typename": "User",
                                            "affiliates_highlighted_label": [],
                                            "avatar": {
                                                "image_url": "https://pbs.twimg.com/profile_images/1782913043279564800/qzq989sC_normal.jpg"
                                            },
                                            "core": {
                                                "created_at": "Mon Mar 11 20:29:42 +0000 2024",
                                                "name": "terminal",
                                                "screen_name": "terminaldotshop"
                                            },
                                            "dm_permissions": {
                                                "can_dm": true,
                                                "can_dm_on_xchat": false
                                            },
                                            "has_graduated_access": true,
                                            "id": "VXNlcjoxNzY3Mjg2Njk2MTEyOTU5NDg4",
                                            "is_blue_verified": true,
                                            "legacy": {
                                                "default_profile": true,
                                                "default_profile_image": false,
                                                "description": "delicious coffee, ethically sourced, and roasted to perfection • order via your terminal • ssh https://t.co/62f84mRBoO • get help @ support@terminal.shop",
                                                "entities": {
                                                    "description": {
                                                        "urls": [
                                                            {
                                                                "display_url": "terminal.shop",
                                                                "expanded_url": "http://terminal.shop",
                                                                "indices": [
                                                                    95,
                                                                    118
                                                                ],
                                                                "url": "https://t.co/62f84mRBoO"
                                                            }
                                                        ]
                                                    },
                                                    "url": {
                                                        "urls": [
                                                            {
                                                                "display_url": "terminal.shop",
                                                                "expanded_url": "http://terminal.shop",
                                                                "indices": [
                                                                    0,
                                                                    23
                                                                ],
                                                                "url": "https://t.co/62f84mRBoO"
                                                            }
                                                        ]
                                                    }
                                                },
                                                "fast_followers_count": 0,
                                                "favourites_count": 1500,
                                                "followers_count": 27129,
                                                "friends_count": 10,
                                                "has_custom_timelines": false,
                                                "is_translator": false,
                                                "listed_count": 69,
                                                "media_count": 386,
                                                "normal_followers_count": 27129,
                                                "pinned_tweet_ids_str": [
                                                    "1948760284971295071"
                                                ],
                                                "possibly_sensitive": false,
                                                "profile_banner_url": "https://pbs.twimg.com/profile_banners/1767286696112959488/1713910238",
                                                "profile_interstitial_type": "",
                                                "statuses_count": 1178,
                                                "translator_type": "none",
                                                "url": "https://t.co/62f84mRBoO",
                                                "want_retweets": false,
                                                "withheld_in_countries": []
                                            },
                                            "location": {
                                                "location": ""
                                            },
                                            "media_permissions": {
                                                "can_media_tag": true
                                            },
                                            "parody_commentary_fan_label": "None",
                                            "privacy": {
                                                "protected": false
                                            },
                                            "profile_image_shape": "Circle",
                                            "relationship_perspectives": {
                                                "following": false
                                            },
                                            "rest_id": "1767286696112959488",
                                            "tipjar_settings": [],
                                            "verification": {
                                                "verified": false
                                            }
                                        }
                                    }
                                }
                            },
                            "display_url": "pic.x.com/USbXsDPhnC",
                            "expanded_url": "https://x.com/terminaldotshop/status/1967718095629455739/video/1",
                            "ext_media_availability": {
                                "status": "Available"
                            },
                            "id_str": "1967717803948990465",
                            "indices": [
                                27,
                                50
                            ],
                            "media_key": "13_1967717803948990465",
                            "media_results": {
                                "result": {
                                    "media_key": "13_1967717803948990465"
                                }
                            },
                            "media_url_https": "https://pbs.twimg.com/amplify_video_thumb/1967717803948990465/img/rlGdOBN65MwKOo7r.jpg",
                            "original_info": {
                                "focus_rects": [],
                                "height": 1920,
                                "width": 1080
                            },
                            "sizes": {
                                "large": {
                                    "h": 1920,
                                    "resize": "fit",
                                    "w": 1080
                                },
                                "medium": {
                                    "h": 1200,
                                    "resize": "fit",
                                    "w": 675
                                },
                                "small": {
                                    "h": 680,
                                    "resize": "fit",
                                    "w": 383
                                },
                                "thumb": {
                                    "h": 150,
                                    "resize": "crop",
                                    "w": 150
                                }
                            },
                            "source_status_id_str": "1967718095629455739",
                            "source_user_id_str": "1767286696112959488",
                            "type": "video",
                            "url": "https://t.co/USbXsDPhnC",
                            "video_info": {
                                "aspect_ratio": [
                                    9,
                                    16
                                ],
                                "duration_millis": 32512,
                                "variants": [
                                    {
                                        "content_type": "application/x-mpegURL",
                                        "url": "https://video.twimg.com/amplify_video/1967717803948990465/pl/4x_BRLVTFkKur38k.m3u8?tag=21&v=1c2"
                                    },
                                    {
                                        "bitrate": 632000,
                                        "content_type": "video/mp4",
                                        "url": "https://video.twimg.com/amplify_video/1967717803948990465/vid/avc1/320x568/W_zVHMqxn5Cn_eOw.mp4?tag=21"
                                    },
                                    {
                                        "bitrate": 950000,
                                        "content_type": "video/mp4",
                                        "url": "https://video.twimg.com/amplify_video/1967717803948990465/vid/avc1/480x852/Fbxd3nquzFboDn3l.mp4?tag=21"
                                    },
                                    {
                                        "bitrate": 2176000,
                                        "content_type": "video/mp4",
                                        "url": "https://video.twimg.com/amplify_video/1967717803948990465/vid/avc1/720x1280/23hCQEpLsrPPtDIG.mp4?tag=21"
                                    },
                                    {
                                        "bitrate": 10368000,
                                        "content_type": "video/mp4",
                                        "url": "https://video.twimg.com/amplify_video/1967717803948990465/vid/avc1/1080x1920/_WrcrNYYZyKii4P8.mp4?tag=21"
                                    }
                                ]
                            }
                        }
                    ],
                    "symbols": [],
                    "timestamps": [],
                    "urls": [],
                    "user_mentions": []
                },
                "favorites": 90,
                "lang": "en",
                "media": {
                    "video": [
                        {
                            "aspect_ratio": [
                                9,
                                16
                            ],
                            "duration": 32512,
                            "id": "1967717803948990465",
                            "media_url_https": "https://pbs.twimg.com/amplify_video_thumb/1967717803948990465/img/rlGdOBN65MwKOo7r.jpg",
                            "original_info": {
                                "focus_rects": [],
                                "height": 1920,
                                "width": 1080
                            },
                            "variants": [
                                {
                                    "content_type": "application/x-mpegURL",
                                    "url": "https://video.twimg.com/amplify_video/1967717803948990465/pl/4x_BRLVTFkKur38k.m3u8?tag=21&v=1c2"
                                },
                                {
                                    "bitrate": 632000,
                                    "content_type": "video/mp4",
                                    "url": "https://video.twimg.com/amplify_video/1967717803948990465/vid/avc1/320x568/W_zVHMqxn5Cn_eOw.mp4?tag=21"
                                },
                                {
                                    "bitrate": 950000,
                                    "content_type": "video/mp4",
                                    "url": "https://video.twimg.com/amplify_video/1967717803948990465/vid/avc1/480x852/Fbxd3nquzFboDn3l.mp4?tag=21"
                                },
                                {
                                    "bitrate": 2176000,
                                    "content_type": "video/mp4",
                                    "url": "https://video.twimg.com/amplify_video/1967717803948990465/vid/avc1/720x1280/23hCQEpLsrPPtDIG.mp4?tag=21"
                                },
                                {
                                    "bitrate": 10368000,
                                    "content_type": "video/mp4",
                                    "url": "https://video.twimg.com/amplify_video/1967717803948990465/vid/avc1/1080x1920/_WrcrNYYZyKii4P8.mp4?tag=21"
                                }
                            ]
                        }
                    ]
                },
                "quotes": 4,
                "replies": 19,
                "retweets": 9,
                "screen_name": "birdabo404",
                "source": "<a href=\"http://twitter.com/download/iphone\" rel=\"nofollow\">Twitter for iPhone</a>",
                "text": "vibe coding in a nutshell. https://t.co/USbXsDPhnC",
                "tweet_id": "1968339805731013021",
                "type": "tweet",
                "user_info": {
                    "avatar": "https://pbs.twimg.com/profile_images/1928463550466662400/85k-9H-G_normal.jpg",
                    "cover_image": "https://pbs.twimg.com/profile_banners/1471482271441960961/1752586974",
                    "created_at": "Thu Dec 16 14:08:15 +0000 2021",
                    "description": "chief shitposting officer @x",
                    "favourites_count": 46174,
                    "followers_count": 8761,
                    "friends_count": 444,
                    "location": "",
                    "name": "sui dev ☄️",
                    "rest_id": "1471482271441960961",
                    "screen_name": "birdabo404",
                    "verified": true,
                    "verified_type": null
                },
                "views": "3033"
            },
            {
                "bookmarks": 166,
                "conversation_id": "1968971817881649435",
                "created_at": "Fri Sep 19 09:33:57 +0000 2025",
                "entities": {
                    "hashtags": [],
                    "media": [
                        {
                            "allow_download_status": {
                                "allow_download": true
                            },
                            "display_url": "pic.x.com/BnW9st6OKr",
                            "expanded_url": "https://x.com/galnagli/status/1968971817881649435/photo/1",
                            "ext_media_availability": {
                                "status": "Available"
                            },
                            "features": {
                                "large": {
                                    "faces": []
                                },
                                "medium": {
                                    "faces": []
                                },
                                "orig": {
                                    "faces": []
                                },
                                "small": {
                                    "faces": []
                                }
                            },
                            "id_str": "1968969130872127488",
                            "indices": [
                                198,
                                221
                            ],
                            "media_key": "3_1968969130872127488",
                            "media_results": {
                                "result": {
                                    "media_key": "3_1968969130872127488"
                                }
                            },
                            "media_url_https": "https://pbs.twimg.com/media/G1Mu_hNXwAAX_K-.jpg",
                            "original_info": {
                                "focus_rects": [
                                    {
                                        "h": 1299,
                                        "w": 2320,
                                        "x": 0,
                                        "y": 0
                                    },
                                    {
                                        "h": 1302,
                                        "w": 1302,
                                        "x": 564,
                                        "y": 0
                                    },
                                    {
                                        "h": 1302,
                                        "w": 1142,
                                        "x": 644,
                                        "y": 0
                                    },
                                    {
                                        "h": 1302,
                                        "w": 651,
                                        "x": 890,
                                        "y": 0
                                    },
                                    {
                                        "h": 1302,
                                        "w": 2320,
                                        "x": 0,
                                        "y": 0
                                    }
                                ],
                                "height": 1302,
                                "width": 2320
                            },
                            "sizes": {
                                "large": {
                                    "h": 1149,
                                    "resize": "fit",
                                    "w": 2048
                                },
                                "medium": {
                                    "h": 673,
                                    "resize": "fit",
                                    "w": 1200
                                },
                                "small": {
                                    "h": 382,
                                    "resize": "fit",
                                    "w": 680
                                },
                                "thumb": {
                                    "h": 150,
                                    "resize": "crop",
                                    "w": 150
                                }
                            },
                            "type": "photo",
                            "url": "https://t.co/BnW9st6OKr"
                        }
                    ],
                    "symbols": [],
                    "timestamps": [],
                    "urls": [],
                    "user_mentions": []
                },
                "favorites": 170,
                "lang": "en",
                "media": {
                    "photo": [
                        {
                            "id": "1968969130872127488",
                            "media_url_https": "https://pbs.twimg.com/media/G1Mu_hNXwAAX_K-.jpg",
                            "sizes": {
                                "h": 673,
                                "w": 1200
                            }
                        }
                    ]
                },
                "quotes": 0,
                "replies": 3,
                "retweets": 28,
                "screen_name": "galnagli",
                "source": "<a href=\"https://mobile.twitter.com\" rel=\"nofollow\">Twitter Web App</a>",
                "text": "I spent the last few weeks digging into hundreds of enterprise-built Vibe Coded applications. \n\nWhen I found a security flaw, it was almost always one of the same 4 simple mistakes. Here they are 🧵 https://t.co/BnW9st6OKr",
                "tweet_id": "1968971817881649435",
                "type": "tweet",
                "user_info": {
                    "avatar": "https://pbs.twimg.com/profile_images/1919200650312765440/pkBhNZgZ_normal.jpg",
                    "cover_image": "https://pbs.twimg.com/profile_banners/1205537370331918336/1729081875",
                    "created_at": "Fri Dec 13 17:18:09 +0000 2019",
                    "description": "Hacker; Head of Threat Exposure at @wiz_io 🧙‍♂️; Bug Bounty Hunter; Live Hacking Events Winner",
                    "favourites_count": 4380,
                    "followers_count": 39329,
                    "friends_count": 482,
                    "location": "",
                    "name": "Nagli",
                    "rest_id": "1205537370331918336",
                    "screen_name": "galnagli",
                    "verified": true,
                    "verified_type": null
                },
                "views": "16004"
            },
            {
                "bookmarks": 3,
                "conversation_id": "1968011900018672016",
                "created_at": "Tue Sep 16 17:59:35 +0000 2025",
                "entities": {
                    "hashtags": [],
                    "media": [
                        {
                            "allow_download_status": {
                                "allow_download": true
                            },
                            "display_url": "pic.x.com/grmaqsmRiX",
                            "expanded_url": "https://x.com/bunnypixel8/status/1968011900018672016/photo/1",
                            "ext_media_availability": {
                                "status": "Available"
                            },
                            "features": {
                                "large": {
                                    "faces": []
                                },
                                "medium": {
                                    "faces": []
                                },
                                "orig": {
                                    "faces": []
                                },
                                "small": {
                                    "faces": []
                                }
                            },
                            "id_str": "1968011889805242368",
                            "indices": [
                                43,
                                66
                            ],
                            "media_key": "3_1968011889805242368",
                            "media_results": {
                                "result": {
                                    "media_key": "3_1968011889805242368"
                                }
                            },
                            "media_url_https": "https://pbs.twimg.com/media/G0_IYwWWMAAMQkY.png",
                            "original_info": {
                                "focus_rects": [
                                    {
                                        "h": 788,
                                        "w": 1408,
                                        "x": 0,
                                        "y": 488
                                    },
                                    {
                                        "h": 1408,
                                        "w": 1408,
                                        "x": 0,
                                        "y": 178
                                    },
                                    {
                                        "h": 1605,
                                        "w": 1408,
                                        "x": 0,
                                        "y": 79
                                    },
                                    {
                                        "h": 1684,
                                        "w": 842,
                                        "x": 566,
                                        "y": 0
                                    },
                                    {
                                        "h": 1684,
                                        "w": 1408,
                                        "x": 0,
                                        "y": 0
                                    }
                                ],
                                "height": 1684,
                                "width": 1408
                            },
                            "sizes": {
                                "large": {
                                    "h": 1684,
                                    "resize": "fit",
                                    "w": 1408
                                },
                                "medium": {
                                    "h": 1200,
                                    "resize": "fit",
                                    "w": 1003
                                },
                                "small": {
                                    "h": 680,
                                    "resize": "fit",
                                    "w": 569
                                },
                                "thumb": {
                                    "h": 150,
                                    "resize": "crop",
                                    "w": 150
                                }
                            },
                            "type": "photo",
                            "url": "https://t.co/grmaqsmRiX"
                        },
                        {
                            "allow_download_status": {
                                "allow_download": true
                            },
                            "display_url": "pic.x.com/grmaqsmRiX",
                            "expanded_url": "https://x.com/bunnypixel8/status/1968011900018672016/photo/1",
                            "ext_media_availability": {
                                "status": "Available"
                            },
                            "features": {
                                "large": {
                                    "faces": [
                                        {
                                            "h": 374,
                                            "w": 374,
                                            "x": 884,
                                            "y": 860
                                        }
                                    ]
                                },
                                "medium": {
                                    "faces": [
                                        {
                                            "h": 259,
                                            "w": 259,
                                            "x": 613,
                                            "y": 597
                                        }
                                    ]
                                },
                                "orig": {
                                    "faces": [
                                        {
                                            "h": 374,
                                            "w": 374,
                                            "x": 884,
                                            "y": 860
                                        }
                                    ]
                                },
                                "small": {
                                    "faces": [
                                        {
                                            "h": 147,
                                            "w": 147,
                                            "x": 347,
                                            "y": 338
                                        }
                                    ]
                                }
                            },
                            "id_str": "1968011889897566208",
                            "indices": [
                                43,
                                66
                            ],
                            "media_key": "3_1968011889897566208",
                            "media_results": {
                                "result": {
                                    "media_key": "3_1968011889897566208"
                                }
                            },
                            "media_url_https": "https://pbs.twimg.com/media/G0_IYwsW8AAbbvF.png",
                            "original_info": {
                                "focus_rects": [
                                    {
                                        "h": 813,
                                        "w": 1452,
                                        "x": 0,
                                        "y": 0
                                    },
                                    {
                                        "h": 1452,
                                        "w": 1452,
                                        "x": 0,
                                        "y": 0
                                    },
                                    {
                                        "h": 1655,
                                        "w": 1452,
                                        "x": 0,
                                        "y": 0
                                    },
                                    {
                                        "h": 1728,
                                        "w": 864,
                                        "x": 0,
                                        "y": 0
                                    },
                                    {
                                        "h": 1728,
                                        "w": 1452,
                                        "x": 0,
                                        "y": 0
                                    }
                                ],
                                "height": 1728,
                                "width": 1452
                            },
                            "sizes": {
                                "large": {
                                    "h": 1728,
                                    "resize": "fit",
                                    "w": 1452
                                },
                                "medium": {
                                    "h": 1200,
                                    "resize": "fit",
                                    "w": 1008
                                },
                                "small": {
                                    "h": 680,
                                    "resize": "fit",
                                    "w": 571
                                },
                                "thumb": {
                                    "h": 150,
                                    "resize": "crop",
                                    "w": 150
                                }
                            },
                            "type": "photo",
                            "url": "https://t.co/grmaqsmRiX"
                        }
                    ],
                    "symbols": [],
                    "timestamps": [],
                    "urls": [],
                    "user_mentions": []
                },
                "favorites": 1,
                "lang": "en",
                "media": {
                    "photo": [
                        {
                            "id": "1968011889805242368",
                            "media_url_https": "https://pbs.twimg.com/media/G0_IYwWWMAAMQkY.png",
                            "sizes": {
                                "h": 1200,
                                "w": 1003
                            }
                        },
                        {
                            "id": "1968011889897566208",
                            "media_url_https": "https://pbs.twimg.com/media/G0_IYwsW8AAbbvF.png",
                            "sizes": {
                                "h": 1200,
                                "w": 1008
                            }
                        }
                    ]
                },
                "quotes": 0,
                "replies": 1,
                "retweets": 0,
                "screen_name": "bunnypixel8",
                "source": "<a href=\"https://mobile.twitter.com\" rel=\"nofollow\">Twitter Web App</a>",
                "text": "Here is YCombinator's guide to vibe coding https://t.co/grmaqsmRiX",
                "tweet_id": "1968011900018672016",
                "type": "tweet",
                "user_info": {
                    "avatar": "https://pbs.twimg.com/profile_images/1753109728476205056/8I6MBLBq_normal.jpg",
                    "cover_image": "https://pbs.twimg.com/profile_banners/1747227400172183552/1707587794",
                    "created_at": "Tue Jan 16 12:01:31 +0000 2024",
                    "description": "https://t.co/IfRVptc6Gj - Manage Claude Code Agent Swarms\nhttps://t.co/7bJiIwXCrf - AI Newsletter",
                    "favourites_count": 206,
                    "followers_count": 165,
                    "friends_count": 50,
                    "location": "Earth",
                    "name": "bunnypixel",
                    "rest_id": "1747227400172183552",
                    "screen_name": "bunnypixel8",
                    "verified": true,
                    "verified_type": null
                },
                "views": "227"
            },
            {
                "bookmarks": 1,
                "conversation_id": "1969131275744125160",
                "created_at": "Fri Sep 19 20:07:35 +0000 2025",
                "entities": {
                    "hashtags": [],
                    "media": [
                        {
                            "additional_media_info": {
                                "monetizable": false
                            },
                            "allow_download_status": {
                                "allow_download": true
                            },
                            "display_url": "pic.x.com/xm4B8GLkb2",
                            "expanded_url": "https://x.com/vpavlin/status/1969131275744125160/video/1",
                            "ext_media_availability": {
                                "status": "Available"
                            },
                            "id_str": "1969130310907412481",
                            "indices": [
                                281,
                                304
                            ],
                            "media_key": "13_1969130310907412481",
                            "media_results": {
                                "result": {
                                    "media_key": "13_1969130310907412481"
                                }
                            },
                            "media_url_https": "https://pbs.twimg.com/amplify_video_thumb/1969130310907412481/img/ycJGqH11RT03Uu9y.jpg",
                            "original_info": {
                                "focus_rects": [],
                                "height": 720,
                                "width": 1150
                            },
                            "sizes": {
                                "large": {
                                    "h": 720,
                                    "resize": "fit",
                                    "w": 1150
                                },
                                "medium": {
                                    "h": 720,
                                    "resize": "fit",
                                    "w": 1150
                                },
                                "small": {
                                    "h": 426,
                                    "resize": "fit",
                                    "w": 680
                                },
                                "thumb": {
                                    "h": 150,
                                    "resize": "crop",
                                    "w": 150
                                }
                            },
                            "type": "video",
                            "url": "https://t.co/xm4B8GLkb2",
                            "video_info": {
                                "aspect_ratio": [
                                    115,
                                    72
                                ],
                                "duration_millis": 560785,
                                "variants": [
                                    {
                                        "content_type": "application/x-mpegURL",
                                        "url": "https://video.twimg.com/amplify_video/1969130310907412481/pl/ALiuJHzpE5LYuIsQ.m3u8?tag=21"
                                    },
                                    {
                                        "bitrate": 256000,
                                        "content_type": "video/mp4",
                                        "url": "https://video.twimg.com/amplify_video/1969130310907412481/vid/avc1/430x270/hlFooM_dDTZFYIrU.mp4?tag=21"
                                    },
                                    {
                                        "bitrate": 832000,
                                        "content_type": "video/mp4",
                                        "url": "https://video.twimg.com/amplify_video/1969130310907412481/vid/avc1/574x360/GGRWsM03hs9L2vsW.mp4?tag=21"
                                    },
                                    {
                                        "bitrate": 2176000,
                                        "content_type": "video/mp4",
                                        "url": "https://video.twimg.com/amplify_video/1969130310907412481/vid/avc1/1150x720/vdzI0OW48Y8KK40C.mp4?tag=21"
                                    }
                                ]
                            }
                        }
                    ],
                    "symbols": [],
                    "timestamps": [],
                    "urls": [],
                    "user_mentions": [
                        {
                            "id_str": "1417373828544487426",
                            "indices": [
                                48,
                                57
                            ],
                            "name": "Waku",
                            "screen_name": "Waku_org"
                        },
                        {
                            "id_str": "1717111170052804608",
                            "indices": [
                                130,
                                141
                            ],
                            "name": "ZKPassport",
                            "screen_name": "ZKPassport"
                        }
                    ]
                },
                "favorites": 12,
                "lang": "en",
                "media": {
                    "video": [
                        {
                            "aspect_ratio": [
                                115,
                                72
                            ],
                            "duration": 560785,
                            "id": "1969130310907412481",
                            "media_url_https": "https://pbs.twimg.com/amplify_video_thumb/1969130310907412481/img/ycJGqH11RT03Uu9y.jpg",
                            "original_info": {
                                "focus_rects": [],
                                "height": 720,
                                "width": 1150
                            },
                            "variants": [
                                {
                                    "content_type": "application/x-mpegURL",
                                    "url": "https://video.twimg.com/amplify_video/1969130310907412481/pl/ALiuJHzpE5LYuIsQ.m3u8?tag=21"
                                },
                                {
                                    "bitrate": 256000,
                                    "content_type": "video/mp4",
                                    "url": "https://video.twimg.com/amplify_video/1969130310907412481/vid/avc1/430x270/hlFooM_dDTZFYIrU.mp4?tag=21"
                                },
                                {
                                    "bitrate": 832000,
                                    "content_type": "video/mp4",
                                    "url": "https://video.twimg.com/amplify_video/1969130310907412481/vid/avc1/574x360/GGRWsM03hs9L2vsW.mp4?tag=21"
                                },
                                {
                                    "bitrate": 2176000,
                                    "content_type": "video/mp4",
                                    "url": "https://video.twimg.com/amplify_video/1969130310907412481/vid/avc1/1150x720/vdzI0OW48Y8KK40C.mp4?tag=21"
                                }
                            ]
                        }
                    ]
                },
                "quotes": 1,
                "replies": 1,
                "retweets": 2,
                "screen_name": "vpavlin",
                "source": "<a href=\"https://mobile.twitter.com\" rel=\"nofollow\">Twitter Web App</a>",
                "text": "One...more...thing...\n\nDo you remember our last @Waku_org vibe coding on OpChan? So, I've finished it today (i.e. now:D)\n\nIt uses @ZKPassport to verify user/identity claims - adulthood, country and gender, then stores them on-chain and displays the claims next to the user address https://t.co/xm4B8GLkb2",
                "tweet_id": "1969131275744125160",
                "type": "tweet",
                "user_info": {
                    "avatar": "https://pbs.twimg.com/profile_images/760222053056274432/MwKmK4J7_normal.jpg",
                    "cover_image": "https://pbs.twimg.com/profile_banners/167701431/1710537216",
                    "created_at": "Sat Jul 17 07:36:57 +0000 2010",
                    "description": "chaos agent at @InstituteFT, @logos_network, @waku_org\n\nI argued about containers, I argue about #web3 now\n\nLaws cannot break math\n\nex-RedHatter",
                    "favourites_count": 18354,
                    "followers_count": 1541,
                    "friends_count": 1122,
                    "location": "Brno",
                    "name": "Václav Pavlín",
                    "rest_id": "167701431",
                    "screen_name": "vpavlin",
                    "verified": true,
                    "verified_type": null
                },
                "views": "335"
            }
        ]
    },
    "docs": "https://api.tikhub.io/#/Twitter-Web-API/fetch_search_timeline_api_v1_twitter_web_fetch_search_timeline_get",
    "message": "Request successful. This request will incur a charge.",
    "message_zh": "请求成功，本次请求将被计费。",
    "params": {
        "cursor": "",
        "keyword": "vibe coding",
        "search_type": "Top"
    },
    "request_id": "370f190b-f79e-4fdb-a2eb-5ccd26c454f8",
    "router": "/api/v1/twitter/web/fetch_search_timeline",
    "support": "Discord: https://discord.gg/aMEAS8Xsvz",
    "time": "2025-09-19 12:26:46",
    "time_stamp": 1758310006,
    "time_zone": "America/Los_Angeles"
}