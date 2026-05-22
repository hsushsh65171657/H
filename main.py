import requests
import re
import time
import random

def get_user_agent():
    useragents = [
        '24/7.0; 380dpi; 1080x1920; OnePlus; ONEPLUS A3010; OnePlus3T; qcom',
        '23/6.0.1; 640dpi; 1440x2392; LGE/lge; RS988; h1; h1',
        '24/7.0; 640dpi; 1440x2560; HUAWEI; LON-L29; HWLON; hi3660',
        '23/6.0.1; 640dpi; 1440x2560; samsung; SM-G935F; hero2lte; samsungexynos8890',
        'iPhone11,8; iOS 13_3; en_US; en-US; scale=2.00; 828x1792; 190542906',
        'iPhone12,1; iOS 13_3; en_US; en-US; scale=2.00; 828x1792; 190542906',
        '27/8.1.0; 320dpi; 720x1362; motorola; motorola one; deen_sprout; qcom',
        '24/7.0; 480dpi; 1080x1920; LENOVO/Lenovo; Lenovo K33b36; K33b36; qcom',
        '23/6.0.1; 320dpi; 720x1280; samsung; SM-J700M; j7elte; samsungexynos7580'
    ]

    ua = random.choice(useragents)
    return f"Instagram 27.0.0.7.97 Android ({ua}; en_US)"


def get_user_id(username):
    try:
        url = f"https://www.instagram.com/{username}/"
        response = requests.get(url)        
        if response.status_code == 200:            
            match = re.search(r'"profilePage_(\d+)"', response.text)
            if match:
                return match.group(1)
            else:
                return "No hands were found "
        elif response.status_code == 404:
            return "Account not found or private "
        else:
            return f"mistake : {response.status_code}"
    except Exception as e:
        return f"mistake : {str(e)}"


def login_and_get_session():
    session = requests.Session()

    url = "https://www.instagram.com/api/v1/web/accounts/login/ajax/"
    tim = str(int(time.time()))
    
    user = input(' [ # ] Gmail or username : ')
    pas = input(' [ # ] Password : ')

    # 🔥 User-Agent
    ua = get_user_agent()
    print(ua)

    # جلب csrf + cookies
    session.get("https://www.instagram.com/", headers={"User-Agent": ua})
    csrf = session.cookies.get("csrftoken")
    
    payload = {
        'enc_password': f"#PWD_INSTAGRAM_BROWSER:0:{tim}:{pas}",
        'username': user
    }
    
    headers = {
        'User-Agent': ua,
        'x-ig-app-id': "936619743392459",
        'x-requested-with': "XMLHttpRequest",
        'x-csrftoken': csrf,
        'referer': "https://www.instagram.com/"
    }

    res = session.post(url, data=payload, headers=headers)
   
    print(res.text)

    if '"authenticated":true' in res.text:
        cookies = session.cookies.get_dict()

        # 🔥 الكوكيز بالشكل المطلوب
        cookie_string = "; ".join([
            f"csrftoken={cookies.get('csrftoken','')}",
            f"rur={cookies.get('rur','')}",
            f"mid={cookies.get('mid','')}",
            f"ds_user_id={cookies.get('ds_user_id','')}",
            f"sessionid={cookies.get('sessionid','')}"
        ]) + ";"

        print('- - - - - - - - - - - - - -')
        print(cookie_string)

    else:
        print(' Error Login')


if __name__ == "__main__":
    login_and_get_session()
    time.sleep(5)
