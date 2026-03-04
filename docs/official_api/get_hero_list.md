# Get Hero List

## cURL
curl 'https://api.gms.moontontech.com/api/gms/source/2669606/2756564' \
  -H 'accept: application/json, text/plain, */*' \
  -H 'accept-language: en-US,en-GB;q=0.9,en;q=0.8' \
  -H 'authorization: CciHBEvFRqQNHGj2djxdUSja7W4=' \
  -H 'content-type: application/json;charset=UTF-8' \
  -H 'origin: https://www.mobilelegends.com' \
  -H 'priority: u=1, i' \
  -H 'referer: https://www.mobilelegends.com/' \
  -H 'sec-ch-ua: "Not:A-Brand";v="99", "Google Chrome";v="145", "Chromium";v="145"' \
  -H 'sec-ch-ua-mobile: ?0' \
  -H 'sec-ch-ua-platform: "macOS"' \
  -H 'sec-fetch-dest: empty' \
  -H 'sec-fetch-mode: cors' \
  -H 'sec-fetch-site: cross-site' \
  -H 'user-agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36' \
  -H 'x-actid: 2669607' \
  -H 'x-appid: 2669606' \
  -H 'x-lang: en' \
  --data-raw '{"pageSize":21,"pageIndex":1,"filters":[{"field":"<hero.data.sortid>","operator":"hasAnyOf","value":[1,2,3,4,5,6]},{"field":"<hero.data.roadsort>","operator":"hasAnyOf","value":[1,2,3,4,5]}],"sorts":[{"data":{"field":"hero_id","order":"desc"},"type":"sequence"}],"fields":["id","hero_id","hero.data.name","hero.data.smallmap","hero.data.sortid","hero.data.roadsort"],"object":[]}'

  ## Response
```
{
    "code": 0,
    "message": "OK",
    "data": {
        "records": [
            {
                "data": {
                    "hero": {
                        "data": {
                            "name": "Sora",
                            "roadsort": [
                                {
                                    "_id": "6685424caa8e7f6ec4703d97",
                                    "caption": "经验路",
                                    "configId": 144237,
                                    "createdAt": 1720009292257,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2732073,
                                        "road_sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/6a246099f7eb83a8856306d8b4c84fc2.svg",
                                        "road_sort_id": "1",
                                        "road_sort_title": "Exp Lane"
                                    },
                                    "dynamic": null,
                                    "id": 2732085,
                                    "linkId": [
                                        2732073
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723022932111,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ],
                            "smallmap": "https://akmweb.youngjoygame.com/web/svnres/img/mlbb/homepage_2_1_40/100_4749a1f7fe99cbedfc5ef23fc1287d6c.png",
                            "sortid": [
                                {
                                    "_id": "6698bfe8613093b976b4a96c",
                                    "caption": "2战士",
                                    "configId": 144237,
                                    "createdAt": 1721286632237,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/629e282165d4b63deceaf350426ea440.png",
                                        "sort_id": "2",
                                        "sort_title": "fighter"
                                    },
                                    "dynamic": null,
                                    "id": 2740659,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023133206,
                                    "updatedUser": "nickjin"
                                },
                                {
                                    "_id": "6698bffd613093b976b4a970",
                                    "caption": "3刺客",
                                    "configId": 144237,
                                    "createdAt": 1721286653803,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/d0b8b65a47fc43dc7bb2bac447072fd2.png",
                                        "sort_id": "3",
                                        "sort_title": "assassin"
                                    },
                                    "dynamic": null,
                                    "id": 2740661,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023131050,
                                    "updatedUser": "nickjin"
                                }
                            ]
                        }
                    },
                    "hero_id": 131,
                    "relation": {
                        "assist": {
                            "target_hero_id": [
                                41,
                                6,
                                19
                            ]
                        },
                        "strong": {
                            "target_hero_id": [
                                18,
                                1,
                                60
                            ]
                        },
                        "weak": {
                            "target_hero_id": [
                                57,
                                17,
                                120
                            ]
                        }
                    }
                },
                "id": 3245715
            },
            {
                "data": {
                    "hero": {
                        "data": {
                            "name": "Obsidia",
                            "roadsort": [
                                {
                                    "_id": "668541a2aa8e7f6ec4703d86",
                                    "caption": "金币路",
                                    "configId": 144237,
                                    "createdAt": 1720009122589,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2732073,
                                        "road_sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/91f817c656908a83c2e24eecb3b70986.svg",
                                        "road_sort_id": "5",
                                        "road_sort_title": "Gold Lane"
                                    },
                                    "dynamic": null,
                                    "id": 2732079,
                                    "linkId": [
                                        2732073
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723022953428,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ],
                            "smallmap": "https://akmweb.youngjoygame.com/web/svnres/img/mlbb/homepage_2_1_18/100_92bcc9ad2c4c8165a888d34f086a4d28.png",
                            "sortid": [
                                {
                                    "_id": "6698c04f613093b976b4a978",
                                    "caption": "5射手",
                                    "configId": 144237,
                                    "createdAt": 1721286735503,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/025c69a764924f4bac526a2662f1a0b9.png",
                                        "sort_id": "5",
                                        "sort_title": "Marksman"
                                    },
                                    "dynamic": null,
                                    "id": 2740665,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023126452,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ]
                        }
                    },
                    "hero_id": 130,
                    "relation": {
                        "assist": {
                            "target_hero_id": [
                                55,
                                34
                            ]
                        },
                        "strong": {
                            "target_hero_id": [
                                21,
                                22,
                                47
                            ]
                        },
                        "weak": {
                            "target_hero_id": [
                                12,
                                18
                            ]
                        }
                    }
                },
                "id": 3131750
            },
            {
                "data": {
                    "hero": {
                        "data": {
                            "name": "Zetian",
                            "roadsort": [
                                {
                                    "_id": "66854225aa8e7f6ec4703d93",
                                    "caption": "中路",
                                    "configId": 144237,
                                    "createdAt": 1720009253985,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2732073,
                                        "road_sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/facab1eacb218d767b5acb80304bfafd.svg",
                                        "road_sort_id": "2",
                                        "road_sort_title": "Mid Lane"
                                    },
                                    "dynamic": null,
                                    "id": 2732084,
                                    "linkId": [
                                        2732073
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723022943932,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ],
                            "smallmap": "https://akmweb.youngjoygame.com/web/svnres/img/mlbb/homepage_1_9_90/100_22dc8b16ea98a735027c3141b74ef841.png",
                            "sortid": [
                                {
                                    "_id": "6698c015613093b976b4a974",
                                    "caption": "4法师",
                                    "configId": 144237,
                                    "createdAt": 1721286677393,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/1c6985dd0caec2028ccb6d1b8ca95e0f.png",
                                        "sort_id": "4",
                                        "sort_title": "mage"
                                    },
                                    "dynamic": null,
                                    "id": 2740663,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023128824,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ]
                        }
                    },
                    "hero_id": 129,
                    "relation": {
                        "assist": {
                            "target_hero_id": [
                                112,
                                14
                            ]
                        },
                        "strong": {
                            "target_hero_id": [
                                2,
                                16
                            ]
                        },
                        "weak": {
                            "target_hero_id": [
                                110
                            ]
                        }
                    }
                },
                "id": 3054554
            },
            {
                "data": {
                    "hero": {
                        "data": {
                            "name": "Kalea",
                            "roadsort": [
                                {
                                    "_id": "66854202aa8e7f6ec4703d8f",
                                    "caption": "辅助",
                                    "configId": 144237,
                                    "createdAt": 1720009218480,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2732073,
                                        "road_sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/a3dbb075b4d8186c29f02f7d47da236a.svg",
                                        "road_sort_id": "3",
                                        "road_sort_title": "Roam"
                                    },
                                    "dynamic": null,
                                    "id": 2732083,
                                    "linkId": [
                                        2732073
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723022949109,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ],
                            "smallmap": "https://akmweb.youngjoygame.com/web/svnres/img/mlbb/homepage_1_9_64/100_9c5f2904026ba88b7aba8c9b2722f4ad.png",
                            "sortid": [
                                {
                                    "_id": "6698c06a613093b976b4a97c",
                                    "caption": "6辅助",
                                    "configId": 144237,
                                    "createdAt": 1721286762785,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/1e4609b25a4cd63ee5a13015d4058159.png",
                                        "sort_id": "6",
                                        "sort_title": "support"
                                    },
                                    "dynamic": null,
                                    "id": 2740666,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023113317,
                                    "updatedUser": "nickjin"
                                },
                                {
                                    "_id": "6698bfe8613093b976b4a96c",
                                    "caption": "2战士",
                                    "configId": 144237,
                                    "createdAt": 1721286632237,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/629e282165d4b63deceaf350426ea440.png",
                                        "sort_id": "2",
                                        "sort_title": "fighter"
                                    },
                                    "dynamic": null,
                                    "id": 2740659,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023133206,
                                    "updatedUser": "nickjin"
                                }
                            ]
                        }
                    },
                    "hero_id": 128,
                    "relation": {
                        "assist": {
                            "target_hero_id": [
                                15,
                                42,
                                13
                            ]
                        },
                        "strong": {
                            "target_hero_id": [
                                18,
                                61
                            ]
                        },
                        "weak": {
                            "target_hero_id": [
                                48,
                                19
                            ]
                        }
                    }
                },
                "id": 2863075
            },
            {
                "data": {
                    "hero": {
                        "data": {
                            "name": "Lukas",
                            "roadsort": [
                                {
                                    "_id": "6685424caa8e7f6ec4703d97",
                                    "caption": "经验路",
                                    "configId": 144237,
                                    "createdAt": 1720009292257,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2732073,
                                        "road_sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/6a246099f7eb83a8856306d8b4c84fc2.svg",
                                        "road_sort_id": "1",
                                        "road_sort_title": "Exp Lane"
                                    },
                                    "dynamic": null,
                                    "id": 2732085,
                                    "linkId": [
                                        2732073
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723022932111,
                                    "updatedUser": "nickjin"
                                },
                                {
                                    "_id": "668541caaa8e7f6ec4703d8a",
                                    "caption": "打野",
                                    "configId": 144237,
                                    "createdAt": 1720009162509,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2732073,
                                        "road_sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/de611167c7310681135f0b4198137bfa.svg",
                                        "road_sort_id": "4",
                                        "road_sort_title": "Jungle"
                                    },
                                    "dynamic": null,
                                    "id": 2732080,
                                    "linkId": [
                                        2732073
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723022951463,
                                    "updatedUser": "nickjin"
                                }
                            ],
                            "smallmap": "https://akmweb.youngjoygame.com/web/svnres/img/mlbb/homepage_1_9_20/100_454c13b2de7b7d1a20fbf553c620510d.png",
                            "sortid": [
                                {
                                    "_id": "6698bfe8613093b976b4a96c",
                                    "caption": "2战士",
                                    "configId": 144237,
                                    "createdAt": 1721286632237,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/629e282165d4b63deceaf350426ea440.png",
                                        "sort_id": "2",
                                        "sort_title": "fighter"
                                    },
                                    "dynamic": null,
                                    "id": 2740659,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023133206,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ]
                        }
                    },
                    "hero_id": 127,
                    "relation": {
                        "assist": {
                            "target_hero_id": [
                                93,
                                6,
                                41
                            ]
                        },
                        "strong": {
                            "target_hero_id": [
                                60,
                                121
                            ]
                        },
                        "weak": {
                            "target_hero_id": [
                                17,
                                57,
                                116
                            ]
                        }
                    }
                },
                "id": 2819992
            },
            {
                "data": {
                    "hero": {
                        "data": {
                            "name": "Suyou",
                            "roadsort": [
                                {
                                    "_id": "668541caaa8e7f6ec4703d8a",
                                    "caption": "打野",
                                    "configId": 144237,
                                    "createdAt": 1720009162509,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2732073,
                                        "road_sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/de611167c7310681135f0b4198137bfa.svg",
                                        "road_sort_id": "4",
                                        "road_sort_title": "Jungle"
                                    },
                                    "dynamic": null,
                                    "id": 2732080,
                                    "linkId": [
                                        2732073
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723022951463,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ],
                            "smallmap": "https://akmweb.youngjoygame.com/web/svnres/img/mlbb/homepage_1_9_20/100_422ffc7849e8bb01629d2423054ed410.png",
                            "sortid": [
                                {
                                    "_id": "6698bffd613093b976b4a970",
                                    "caption": "3刺客",
                                    "configId": 144237,
                                    "createdAt": 1721286653803,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/d0b8b65a47fc43dc7bb2bac447072fd2.png",
                                        "sort_id": "3",
                                        "sort_title": "assassin"
                                    },
                                    "dynamic": null,
                                    "id": 2740661,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023131050,
                                    "updatedUser": "nickjin"
                                },
                                {
                                    "_id": "6698bfe8613093b976b4a96c",
                                    "caption": "2战士",
                                    "configId": 144237,
                                    "createdAt": 1721286632237,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/629e282165d4b63deceaf350426ea440.png",
                                        "sort_id": "2",
                                        "sort_title": "fighter"
                                    },
                                    "dynamic": null,
                                    "id": 2740659,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023133206,
                                    "updatedUser": "nickjin"
                                }
                            ]
                        }
                    },
                    "hero_id": 126,
                    "relation": {
                        "assist": {
                            "target_hero_id": [
                                14,
                                6
                            ]
                        },
                        "strong": {
                            "target_hero_id": [
                                121,
                                115
                            ]
                        },
                        "weak": {
                            "target_hero_id": [
                                114,
                                77
                            ]
                        }
                    }
                },
                "id": 2763832
            },
            {
                "data": {
                    "hero": {
                        "data": {
                            "name": "Zhuxin",
                            "roadsort": [
                                {
                                    "_id": "66854225aa8e7f6ec4703d93",
                                    "caption": "中路",
                                    "configId": 144237,
                                    "createdAt": 1720009253985,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2732073,
                                        "road_sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/facab1eacb218d767b5acb80304bfafd.svg",
                                        "road_sort_id": "2",
                                        "road_sort_title": "Mid Lane"
                                    },
                                    "dynamic": null,
                                    "id": 2732084,
                                    "linkId": [
                                        2732073
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723022943932,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ],
                            "smallmap": "https://akmweb.youngjoygame.com/web/svnres/img/mlbb/homepage_92/100_13cfeec4bec7a27a09677e519f1ef9d2.png",
                            "sortid": [
                                {
                                    "_id": "6698c015613093b976b4a974",
                                    "caption": "4法师",
                                    "configId": 144237,
                                    "createdAt": 1721286677393,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/1c6985dd0caec2028ccb6d1b8ca95e0f.png",
                                        "sort_id": "4",
                                        "sort_title": "mage"
                                    },
                                    "dynamic": null,
                                    "id": 2740663,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023128824,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ]
                        }
                    },
                    "hero_id": 125,
                    "relation": {
                        "assist": {
                            "target_hero_id": [
                                123,
                                71,
                                70
                            ]
                        },
                        "strong": {
                            "target_hero_id": [
                                33,
                                94
                            ]
                        },
                        "weak": {
                            "target_hero_id": [
                                3,
                                17
                            ]
                        }
                    }
                },
                "id": 2727282
            },
            {
                "data": {
                    "hero": {
                        "data": {
                            "name": "Chip",
                            "roadsort": [
                                {
                                    "_id": "66854202aa8e7f6ec4703d8f",
                                    "caption": "辅助",
                                    "configId": 144237,
                                    "createdAt": 1720009218480,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2732073,
                                        "road_sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/a3dbb075b4d8186c29f02f7d47da236a.svg",
                                        "road_sort_id": "3",
                                        "road_sort_title": "Roam"
                                    },
                                    "dynamic": null,
                                    "id": 2732083,
                                    "linkId": [
                                        2732073
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723022949109,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ],
                            "smallmap": "https://akmweb.youngjoygame.com/web/svnres/img/mlbb/homepage/100_85e15c66733cab7d8d73f7f725f31f1e.png",
                            "sortid": [
                                {
                                    "_id": "6698c06a613093b976b4a97c",
                                    "caption": "6辅助",
                                    "configId": 144237,
                                    "createdAt": 1721286762785,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/1e4609b25a4cd63ee5a13015d4058159.png",
                                        "sort_id": "6",
                                        "sort_title": "support"
                                    },
                                    "dynamic": null,
                                    "id": 2740666,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023113317,
                                    "updatedUser": "nickjin"
                                },
                                {
                                    "_id": "6698bfbc613093b976b4a949",
                                    "caption": "1坦克",
                                    "configId": 144237,
                                    "createdAt": 1721286588147,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/60638c59536d9505c9c731af13f7fdfd.png",
                                        "sort_id": "1",
                                        "sort_title": "tank"
                                    },
                                    "dynamic": null,
                                    "id": 2740657,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023135175,
                                    "updatedUser": "nickjin"
                                }
                            ]
                        }
                    },
                    "hero_id": 124,
                    "relation": {
                        "assist": {
                            "target_hero_id": [
                                28,
                                60,
                                75
                            ]
                        },
                        "strong": {
                            "target_hero_id": [
                                38,
                                18,
                                121
                            ]
                        },
                        "weak": {
                            "target_hero_id": [
                                99,
                                6
                            ]
                        }
                    }
                },
                "id": 2692209
            },
            {
                "data": {
                    "hero": {
                        "data": {
                            "name": "Cici",
                            "roadsort": [
                                {
                                    "_id": "6685424caa8e7f6ec4703d97",
                                    "caption": "经验路",
                                    "configId": 144237,
                                    "createdAt": 1720009292257,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2732073,
                                        "road_sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/6a246099f7eb83a8856306d8b4c84fc2.svg",
                                        "road_sort_id": "1",
                                        "road_sort_title": "Exp Lane"
                                    },
                                    "dynamic": null,
                                    "id": 2732085,
                                    "linkId": [
                                        2732073
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723022932111,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ],
                            "smallmap": "https://akmweb.youngjoygame.com/web/svnres/img/mlbb/homepage/100_4f970eb4b44b8c9fff2c511d8e856ff4.png",
                            "sortid": [
                                {
                                    "_id": "6698bfe8613093b976b4a96c",
                                    "caption": "2战士",
                                    "configId": 144237,
                                    "createdAt": 1721286632237,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/629e282165d4b63deceaf350426ea440.png",
                                        "sort_id": "2",
                                        "sort_title": "fighter"
                                    },
                                    "dynamic": null,
                                    "id": 2740659,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023133206,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ]
                        }
                    },
                    "hero_id": 123,
                    "relation": {
                        "assist": {
                            "target_hero_id": [
                                55,
                                112,
                                0
                            ]
                        },
                        "strong": {
                            "target_hero_id": [
                                117,
                                19,
                                0
                            ]
                        },
                        "weak": {
                            "target_hero_id": [
                                3,
                                62
                            ]
                        }
                    }
                },
                "id": 2678859
            },
            {
                "data": {
                    "hero": {
                        "data": {
                            "name": "Nolan",
                            "roadsort": [
                                {
                                    "_id": "668541caaa8e7f6ec4703d8a",
                                    "caption": "打野",
                                    "configId": 144237,
                                    "createdAt": 1720009162509,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2732073,
                                        "road_sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/de611167c7310681135f0b4198137bfa.svg",
                                        "road_sort_id": "4",
                                        "road_sort_title": "Jungle"
                                    },
                                    "dynamic": null,
                                    "id": 2732080,
                                    "linkId": [
                                        2732073
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723022951463,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ],
                            "smallmap": "https://akmweb.youngjoygame.com/web/svnres/img/mlbb/homepage/100_0495066df0d828c149e7fe89aa63078b.png",
                            "sortid": [
                                {
                                    "_id": "6698bffd613093b976b4a970",
                                    "caption": "3刺客",
                                    "configId": 144237,
                                    "createdAt": 1721286653803,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/d0b8b65a47fc43dc7bb2bac447072fd2.png",
                                        "sort_id": "3",
                                        "sort_title": "assassin"
                                    },
                                    "dynamic": null,
                                    "id": 2740661,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023131050,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ]
                        }
                    },
                    "hero_id": 122,
                    "relation": {
                        "assist": {
                            "target_hero_id": [
                                6,
                                41,
                                0
                            ]
                        },
                        "strong": {
                            "target_hero_id": [
                                60,
                                15,
                                0
                            ]
                        },
                        "weak": {
                            "target_hero_id": [
                                72,
                                117
                            ]
                        }
                    }
                },
                "id": 2678858
            },
            {
                "data": {
                    "hero": {
                        "data": {
                            "name": "Ixia",
                            "roadsort": [
                                {
                                    "_id": "668541a2aa8e7f6ec4703d86",
                                    "caption": "金币路",
                                    "configId": 144237,
                                    "createdAt": 1720009122589,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2732073,
                                        "road_sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/91f817c656908a83c2e24eecb3b70986.svg",
                                        "road_sort_id": "5",
                                        "road_sort_title": "Gold Lane"
                                    },
                                    "dynamic": null,
                                    "id": 2732079,
                                    "linkId": [
                                        2732073
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723022953428,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ],
                            "smallmap": "https://akmweb.youngjoygame.com/web/svnres/img/mlbb/homepage/100_c5f758bd1141327d36f2c77928268ab7.png",
                            "sortid": [
                                {
                                    "_id": "6698c04f613093b976b4a978",
                                    "caption": "5射手",
                                    "configId": 144237,
                                    "createdAt": 1721286735503,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/025c69a764924f4bac526a2662f1a0b9.png",
                                        "sort_id": "5",
                                        "sort_title": "Marksman"
                                    },
                                    "dynamic": null,
                                    "id": 2740665,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023126452,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ]
                        }
                    },
                    "hero_id": 121,
                    "relation": {
                        "assist": {
                            "target_hero_id": [
                                117,
                                11,
                                0
                            ]
                        },
                        "strong": {
                            "target_hero_id": [
                                117,
                                11,
                                0
                            ]
                        },
                        "weak": {
                            "target_hero_id": [
                                3,
                                109
                            ]
                        }
                    }
                },
                "id": 2678857
            },
            {
                "data": {
                    "hero": {
                        "data": {
                            "name": "Arlott",
                            "roadsort": [
                                {
                                    "_id": "6685424caa8e7f6ec4703d97",
                                    "caption": "经验路",
                                    "configId": 144237,
                                    "createdAt": 1720009292257,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2732073,
                                        "road_sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/6a246099f7eb83a8856306d8b4c84fc2.svg",
                                        "road_sort_id": "1",
                                        "road_sort_title": "Exp Lane"
                                    },
                                    "dynamic": null,
                                    "id": 2732085,
                                    "linkId": [
                                        2732073
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723022932111,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ],
                            "smallmap": "https://akmweb.youngjoygame.com/web/svnres/img/mlbb/homepage/100_01450fec4397f8780ce0d11ab652c73d.png",
                            "sortid": [
                                {
                                    "_id": "6698bfe8613093b976b4a96c",
                                    "caption": "2战士",
                                    "configId": 144237,
                                    "createdAt": 1721286632237,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/629e282165d4b63deceaf350426ea440.png",
                                        "sort_id": "2",
                                        "sort_title": "fighter"
                                    },
                                    "dynamic": null,
                                    "id": 2740659,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023133206,
                                    "updatedUser": "nickjin"
                                },
                                {
                                    "_id": "6698bffd613093b976b4a970",
                                    "caption": "3刺客",
                                    "configId": 144237,
                                    "createdAt": 1721286653803,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/d0b8b65a47fc43dc7bb2bac447072fd2.png",
                                        "sort_id": "3",
                                        "sort_title": "assassin"
                                    },
                                    "dynamic": null,
                                    "id": 2740661,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023131050,
                                    "updatedUser": "nickjin"
                                }
                            ]
                        }
                    },
                    "hero_id": 120,
                    "relation": {
                        "assist": {
                            "target_hero_id": [
                                41,
                                93,
                                0
                            ]
                        },
                        "strong": {
                            "target_hero_id": [
                                27,
                                16,
                                0
                            ]
                        },
                        "weak": {
                            "target_hero_id": [
                                72,
                                117
                            ]
                        }
                    }
                },
                "id": 2678856
            },
            {
                "data": {
                    "hero": {
                        "data": {
                            "name": "Novaria",
                            "roadsort": [
                                {
                                    "_id": "66854225aa8e7f6ec4703d93",
                                    "caption": "中路",
                                    "configId": 144237,
                                    "createdAt": 1720009253985,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2732073,
                                        "road_sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/facab1eacb218d767b5acb80304bfafd.svg",
                                        "road_sort_id": "2",
                                        "road_sort_title": "Mid Lane"
                                    },
                                    "dynamic": null,
                                    "id": 2732084,
                                    "linkId": [
                                        2732073
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723022943932,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ],
                            "smallmap": "https://akmweb.youngjoygame.com/web/svnres/img/mlbb/homepage/100_12c811236741ae8e3fbdaa2d884b30a2.png",
                            "sortid": [
                                {
                                    "_id": "6698c015613093b976b4a974",
                                    "caption": "4法师",
                                    "configId": 144237,
                                    "createdAt": 1721286677393,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/1c6985dd0caec2028ccb6d1b8ca95e0f.png",
                                        "sort_id": "4",
                                        "sort_title": "mage"
                                    },
                                    "dynamic": null,
                                    "id": 2740663,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023128824,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ]
                        }
                    },
                    "hero_id": 119,
                    "relation": {
                        "assist": {
                            "target_hero_id": [
                                105,
                                18,
                                0
                            ]
                        },
                        "strong": {
                            "target_hero_id": [
                                15,
                                46,
                                0
                            ]
                        },
                        "weak": {
                            "target_hero_id": [
                                3,
                                21
                            ]
                        }
                    }
                },
                "id": 2678855
            },
            {
                "data": {
                    "hero": {
                        "data": {
                            "name": "Joy",
                            "roadsort": [
                                {
                                    "_id": "668541caaa8e7f6ec4703d8a",
                                    "caption": "打野",
                                    "configId": 144237,
                                    "createdAt": 1720009162509,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2732073,
                                        "road_sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/de611167c7310681135f0b4198137bfa.svg",
                                        "road_sort_id": "4",
                                        "road_sort_title": "Jungle"
                                    },
                                    "dynamic": null,
                                    "id": 2732080,
                                    "linkId": [
                                        2732073
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723022951463,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ],
                            "smallmap": "https://akmweb.youngjoygame.com/web/svnres/img/mlbb/homepage/100_6b5570b0e557e36501b4228fcdfcf164.png",
                            "sortid": [
                                {
                                    "_id": "6698bffd613093b976b4a970",
                                    "caption": "3刺客",
                                    "configId": 144237,
                                    "createdAt": 1721286653803,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/d0b8b65a47fc43dc7bb2bac447072fd2.png",
                                        "sort_id": "3",
                                        "sort_title": "assassin"
                                    },
                                    "dynamic": null,
                                    "id": 2740661,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023131050,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ]
                        }
                    },
                    "hero_id": 118,
                    "relation": {
                        "assist": {
                            "target_hero_id": [
                                55,
                                49,
                                0
                            ]
                        },
                        "strong": {
                            "target_hero_id": [
                                115,
                                38,
                                0
                            ]
                        },
                        "weak": {
                            "target_hero_id": [
                                74,
                                78
                            ]
                        }
                    }
                },
                "id": 2678854
            },
            {
                "data": {
                    "hero": {
                        "data": {
                            "name": "Fredrinn",
                            "roadsort": [
                                {
                                    "_id": "668541caaa8e7f6ec4703d8a",
                                    "caption": "打野",
                                    "configId": 144237,
                                    "createdAt": 1720009162509,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2732073,
                                        "road_sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/de611167c7310681135f0b4198137bfa.svg",
                                        "road_sort_id": "4",
                                        "road_sort_title": "Jungle"
                                    },
                                    "dynamic": null,
                                    "id": 2732080,
                                    "linkId": [
                                        2732073
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723022951463,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ],
                            "smallmap": "https://akmweb.youngjoygame.com/web/svnres/img/mlbb/homepage/100_3f574825bd9192094f047a4abc6d5d05.png",
                            "sortid": [
                                {
                                    "_id": "6698bfe8613093b976b4a96c",
                                    "caption": "2战士",
                                    "configId": 144237,
                                    "createdAt": 1721286632237,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/629e282165d4b63deceaf350426ea440.png",
                                        "sort_id": "2",
                                        "sort_title": "fighter"
                                    },
                                    "dynamic": null,
                                    "id": 2740659,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023133206,
                                    "updatedUser": "nickjin"
                                },
                                {
                                    "_id": "6698bfbc613093b976b4a949",
                                    "caption": "1坦克",
                                    "configId": 144237,
                                    "createdAt": 1721286588147,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/60638c59536d9505c9c731af13f7fdfd.png",
                                        "sort_id": "1",
                                        "sort_title": "tank"
                                    },
                                    "dynamic": null,
                                    "id": 2740657,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023135175,
                                    "updatedUser": "nickjin"
                                }
                            ]
                        }
                    },
                    "hero_id": 117,
                    "relation": {
                        "assist": {
                            "target_hero_id": [
                                55,
                                112,
                                0
                            ]
                        },
                        "strong": {
                            "target_hero_id": [
                                66,
                                15,
                                0
                            ]
                        },
                        "weak": {
                            "target_hero_id": [
                                40,
                                53
                            ]
                        }
                    }
                },
                "id": 2678853
            },
            {
                "data": {
                    "hero": {
                        "data": {
                            "name": "Julian",
                            "roadsort": [
                                {
                                    "_id": "668541caaa8e7f6ec4703d8a",
                                    "caption": "打野",
                                    "configId": 144237,
                                    "createdAt": 1720009162509,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2732073,
                                        "road_sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/de611167c7310681135f0b4198137bfa.svg",
                                        "road_sort_id": "4",
                                        "road_sort_title": "Jungle"
                                    },
                                    "dynamic": null,
                                    "id": 2732080,
                                    "linkId": [
                                        2732073
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723022951463,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ],
                            "smallmap": "https://akmweb.youngjoygame.com/web/svnres/img/mlbb/homepage/100_44891c699fb1c00fc4a7fa59ea95b8b3.png",
                            "sortid": [
                                {
                                    "_id": "6698bffd613093b976b4a970",
                                    "caption": "3刺客",
                                    "configId": 144237,
                                    "createdAt": 1721286653803,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/d0b8b65a47fc43dc7bb2bac447072fd2.png",
                                        "sort_id": "3",
                                        "sort_title": "assassin"
                                    },
                                    "dynamic": null,
                                    "id": 2740661,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023131050,
                                    "updatedUser": "nickjin"
                                },
                                {
                                    "_id": "6698bfe8613093b976b4a96c",
                                    "caption": "2战士",
                                    "configId": 144237,
                                    "createdAt": 1721286632237,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/629e282165d4b63deceaf350426ea440.png",
                                        "sort_id": "2",
                                        "sort_title": "fighter"
                                    },
                                    "dynamic": null,
                                    "id": 2740659,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023133206,
                                    "updatedUser": "nickjin"
                                }
                            ]
                        }
                    },
                    "hero_id": 116,
                    "relation": {
                        "assist": {
                            "target_hero_id": [
                                55,
                                48,
                                0
                            ]
                        },
                        "strong": {
                            "target_hero_id": [
                                91,
                                64,
                                0
                            ]
                        },
                        "weak": {
                            "target_hero_id": [
                                118,
                                73
                            ]
                        }
                    }
                },
                "id": 2678852
            },
            {
                "data": {
                    "hero": {
                        "data": {
                            "name": "Xavier",
                            "roadsort": [
                                {
                                    "_id": "66854225aa8e7f6ec4703d93",
                                    "caption": "中路",
                                    "configId": 144237,
                                    "createdAt": 1720009253985,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2732073,
                                        "road_sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/facab1eacb218d767b5acb80304bfafd.svg",
                                        "road_sort_id": "2",
                                        "road_sort_title": "Mid Lane"
                                    },
                                    "dynamic": null,
                                    "id": 2732084,
                                    "linkId": [
                                        2732073
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723022943932,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ],
                            "smallmap": "https://akmweb.youngjoygame.com/web/svnres/img/mlbb/homepage_2_1_18_2/100_50a5b0dd98ed2378d9f618e5ef0d47b2.png",
                            "sortid": [
                                {
                                    "_id": "6698c015613093b976b4a974",
                                    "caption": "4法师",
                                    "configId": 144237,
                                    "createdAt": 1721286677393,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/1c6985dd0caec2028ccb6d1b8ca95e0f.png",
                                        "sort_id": "4",
                                        "sort_title": "mage"
                                    },
                                    "dynamic": null,
                                    "id": 2740663,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023128824,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ]
                        }
                    },
                    "hero_id": 115,
                    "relation": {
                        "assist": {
                            "target_hero_id": [
                                92,
                                93,
                                0
                            ]
                        },
                        "strong": {
                            "target_hero_id": [
                                60,
                                76,
                                0
                            ]
                        },
                        "weak": {
                            "target_hero_id": [
                                97,
                                21,
                                24
                            ]
                        }
                    }
                },
                "id": 2678851
            },
            {
                "data": {
                    "hero": {
                        "data": {
                            "name": "Melissa",
                            "roadsort": [
                                {
                                    "_id": "668541a2aa8e7f6ec4703d86",
                                    "caption": "金币路",
                                    "configId": 144237,
                                    "createdAt": 1720009122589,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2732073,
                                        "road_sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/91f817c656908a83c2e24eecb3b70986.svg",
                                        "road_sort_id": "5",
                                        "road_sort_title": "Gold Lane"
                                    },
                                    "dynamic": null,
                                    "id": 2732079,
                                    "linkId": [
                                        2732073
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723022953428,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ],
                            "smallmap": "https://akmweb.youngjoygame.com/web/svnres/img/mlbb/homepage_2_1_18_2/100_8044c8e2e966533e8978b20f4ecb5cd9.png",
                            "sortid": [
                                {
                                    "_id": "6698c04f613093b976b4a978",
                                    "caption": "5射手",
                                    "configId": 144237,
                                    "createdAt": 1721286735503,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/025c69a764924f4bac526a2662f1a0b9.png",
                                        "sort_id": "5",
                                        "sort_title": "Marksman"
                                    },
                                    "dynamic": null,
                                    "id": 2740665,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023126452,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ]
                        }
                    },
                    "hero_id": 114,
                    "relation": {
                        "assist": {
                            "target_hero_id": [
                                6,
                                19,
                                0
                            ]
                        },
                        "strong": {
                            "target_hero_id": [
                                27,
                                16,
                                0
                            ]
                        },
                        "weak": {
                            "target_hero_id": [
                                115,
                                5,
                                0
                            ]
                        }
                    }
                },
                "id": 2678850
            },
            {
                "data": {
                    "hero": {
                        "data": {
                            "name": "Yin",
                            "roadsort": [
                                {
                                    "_id": "668541caaa8e7f6ec4703d8a",
                                    "caption": "打野",
                                    "configId": 144237,
                                    "createdAt": 1720009162509,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2732073,
                                        "road_sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/de611167c7310681135f0b4198137bfa.svg",
                                        "road_sort_id": "4",
                                        "road_sort_title": "Jungle"
                                    },
                                    "dynamic": null,
                                    "id": 2732080,
                                    "linkId": [
                                        2732073
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723022951463,
                                    "updatedUser": "nickjin"
                                },
                                {
                                    "_id": "6685424caa8e7f6ec4703d97",
                                    "caption": "经验路",
                                    "configId": 144237,
                                    "createdAt": 1720009292257,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2732073,
                                        "road_sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/6a246099f7eb83a8856306d8b4c84fc2.svg",
                                        "road_sort_id": "1",
                                        "road_sort_title": "Exp Lane"
                                    },
                                    "dynamic": null,
                                    "id": 2732085,
                                    "linkId": [
                                        2732073
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723022932111,
                                    "updatedUser": "nickjin"
                                }
                            ],
                            "smallmap": "https://akmweb.youngjoygame.com/web/svnres/img/mlbb/homepage_92/100_95836476311e2026077d87eb2373a281.png",
                            "sortid": [
                                {
                                    "_id": "6698bfe8613093b976b4a96c",
                                    "caption": "2战士",
                                    "configId": 144237,
                                    "createdAt": 1721286632237,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/629e282165d4b63deceaf350426ea440.png",
                                        "sort_id": "2",
                                        "sort_title": "fighter"
                                    },
                                    "dynamic": null,
                                    "id": 2740659,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023133206,
                                    "updatedUser": "nickjin"
                                },
                                {
                                    "_id": "6698bffd613093b976b4a970",
                                    "caption": "3刺客",
                                    "configId": 144237,
                                    "createdAt": 1721286653803,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/d0b8b65a47fc43dc7bb2bac447072fd2.png",
                                        "sort_id": "3",
                                        "sort_title": "assassin"
                                    },
                                    "dynamic": null,
                                    "id": 2740661,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023131050,
                                    "updatedUser": "nickjin"
                                }
                            ]
                        }
                    },
                    "hero_id": 113,
                    "relation": {
                        "assist": {
                            "target_hero_id": [
                                102,
                                14,
                                0
                            ]
                        },
                        "strong": {
                            "target_hero_id": [
                                18,
                                91,
                                0
                            ]
                        },
                        "weak": {
                            "target_hero_id": [
                                117,
                                77,
                                0
                            ]
                        }
                    }
                },
                "id": 2678849
            },
            {
                "data": {
                    "hero": {
                        "data": {
                            "name": "Floryn",
                            "roadsort": [
                                {
                                    "_id": "66854202aa8e7f6ec4703d8f",
                                    "caption": "辅助",
                                    "configId": 144237,
                                    "createdAt": 1720009218480,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2732073,
                                        "road_sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/a3dbb075b4d8186c29f02f7d47da236a.svg",
                                        "road_sort_id": "3",
                                        "road_sort_title": "Roam"
                                    },
                                    "dynamic": null,
                                    "id": 2732083,
                                    "linkId": [
                                        2732073
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723022949109,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ],
                            "smallmap": "https://akmweb.youngjoygame.com/web/svnres/img/mlbb/homepage/100_5168f0a54304b2f20f976a1ffa96e1dc.png",
                            "sortid": [
                                {
                                    "_id": "6698c06a613093b976b4a97c",
                                    "caption": "6辅助",
                                    "configId": 144237,
                                    "createdAt": 1721286762785,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/1e4609b25a4cd63ee5a13015d4058159.png",
                                        "sort_id": "6",
                                        "sort_title": "support"
                                    },
                                    "dynamic": null,
                                    "id": 2740666,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023113317,
                                    "updatedUser": "nickjin"
                                },
                                ""
                            ]
                        }
                    },
                    "hero_id": 112,
                    "relation": {
                        "assist": {
                            "target_hero_id": [
                                82,
                                72,
                                0
                            ]
                        },
                        "strong": {
                            "target_hero_id": [
                                59,
                                20,
                                0
                            ]
                        },
                        "weak": {
                            "target_hero_id": [
                                8,
                                3,
                                0
                            ]
                        }
                    }
                },
                "id": 2678848
            },
            {
                "data": {
                    "hero": {
                        "data": {
                            "name": "Edith",
                            "roadsort": [
                                {
                                    "_id": "6685424caa8e7f6ec4703d97",
                                    "caption": "经验路",
                                    "configId": 144237,
                                    "createdAt": 1720009292257,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2732073,
                                        "road_sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/6a246099f7eb83a8856306d8b4c84fc2.svg",
                                        "road_sort_id": "1",
                                        "road_sort_title": "Exp Lane"
                                    },
                                    "dynamic": null,
                                    "id": 2732085,
                                    "linkId": [
                                        2732073
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723022932111,
                                    "updatedUser": "nickjin"
                                },
                                {
                                    "_id": "66854202aa8e7f6ec4703d8f",
                                    "caption": "辅助",
                                    "configId": 144237,
                                    "createdAt": 1720009218480,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2732073,
                                        "road_sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/a3dbb075b4d8186c29f02f7d47da236a.svg",
                                        "road_sort_id": "3",
                                        "road_sort_title": "Roam"
                                    },
                                    "dynamic": null,
                                    "id": 2732083,
                                    "linkId": [
                                        2732073
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723022949109,
                                    "updatedUser": "nickjin"
                                }
                            ],
                            "smallmap": "https://akmweb.youngjoygame.com/web/svnres/img/mlbb/homepage/100_352f65059bc1180ae0fc066003d628e0.png",
                            "sortid": [
                                {
                                    "_id": "6698bfbc613093b976b4a949",
                                    "caption": "1坦克",
                                    "configId": 144237,
                                    "createdAt": 1721286588147,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/60638c59536d9505c9c731af13f7fdfd.png",
                                        "sort_id": "1",
                                        "sort_title": "tank"
                                    },
                                    "dynamic": null,
                                    "id": 2740657,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023135175,
                                    "updatedUser": "nickjin"
                                },
                                {
                                    "_id": "6698c04f613093b976b4a978",
                                    "caption": "5射手",
                                    "configId": 144237,
                                    "createdAt": 1721286735503,
                                    "createdUser": "nickjin",
                                    "data": {
                                        "_object": 2740651,
                                        "sort_icon": "https://akmweb.youngjoygame.com/web/gms/image/025c69a764924f4bac526a2662f1a0b9.png",
                                        "sort_id": "5",
                                        "sort_title": "Marksman"
                                    },
                                    "dynamic": null,
                                    "id": 2740665,
                                    "linkId": [
                                        2740651
                                    ],
                                    "sort": 0,
                                    "updatedAt": 1723023126452,
                                    "updatedUser": "nickjin"
                                }
                            ]
                        }
                    },
                    "hero_id": 111,
                    "relation": {
                        "assist": {
                            "target_hero_id": [
                                19,
                                93,
                                0
                            ]
                        },
                        "strong": {
                            "target_hero_id": [
                                16,
                                108,
                                0
                            ]
                        },
                        "weak": {
                            "target_hero_id": [
                                60,
                                89,
                                0
                            ]
                        }
                    }
                },
                "id": 2678847
            }
        ],
        "total": 131
    }
}
```