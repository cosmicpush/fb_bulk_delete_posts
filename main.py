import requests





# Replace these placeholders with your actual values.


ACCESS_TOKEN = 'YOUR_FACEOOK_PAGE_ACCESS_TOKEN'
PAGE_ID = 'YOUR_FACEBOOK_PAGE_ID'





def get_page_posts(page_id, access_token, next_page_url=None):


    """Get all posts from the Facebook page with handling pagination"""


    if next_page_url:


        response = requests.get(next_page_url)


    else:


        url = f'https://graph.facebook.com/v17.0/{page_id}/posts'


        params = {'access_token': access_token}


        response = requests.get(url, params=params)


    return response.json()





def delete_post(post_id, access_token):


    """Delete a specific post by ID"""


    url = f'https://graph.facebook.com/v17.0/{post_id}'


    params = {'access_token': access_token}


    response = requests.delete(url, params=params)


    return response.json()





def delete_all_page_posts(page_id, access_token):


    """Fetch and delete all posts from a Facebook page with pagination handling"""


    next_page_url = None


    while True:


        posts_data = get_page_posts(page_id, access_token, next_page_url)


        posts = posts_data.get('data', [])





        if not posts:


            print("No more posts to delete.")


            break





        for post in posts:


            post_id = post['id']


            result = delete_post(post_id, access_token)


            print(f'Deleted post {post_id}: {result}')





        # Check if there is a next page of posts


        paging = posts_data.get('paging', {})


        next_page_url = paging.get('next')


        if not next_page_url:


            break





# Start the deletion process


delete_all_page_posts(PAGE_ID, ACCESS_TOKEN)



