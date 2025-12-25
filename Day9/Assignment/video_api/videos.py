
# import Flask class from flask module
from flask import Flask, request

from utils.executeQuery import executeQuery
from utils.executeSelectQuery import executeSelectQuery

# create a server usinf Flask
server = Flask(__name__)

@server.get('/')
def homepage():
    return "<html><body><h1>This is home page</h1></body></html>"

@server.route('/video', methods=['POST'])
def create_videos():

    if not request.is_json:
        return {"error": "content-type must be application/json"}
    
    data=request.get_json()
    # video_id=request.get_json.get('video_id')
    course_id=data.get('course_id')
    title=data.get('title')
    description=data.get('description')
    youtube_url=data.get('youtube_url')
    # added_at=request.get_json.get('added_at')

    # create a query to add student into table
    query = f"insert into videos(course_id,title,description,youtube_url) values({course_id}, '{title}', '{description}','{youtube_url}');"

    #print(query)
    #execute the query 
    executeQuery(query=query)

    return {
        "message": "Video added successfully",
        "course_id":course_id
    }

@server.route('/video', methods=['GET'])
def retrieve_videos():
    course_id=request.args.get('course_id')

    if course_id:
        query=f"SELECT * FROM videos WHERE course_id='{course_id}'"
    else:
        query = "select * from videos;"

    # execute select query
    data = executeSelectQuery(query=query)

    return {
        "course_id": course_id,
        "videos":data
    }



@server.route('/video/update/<int:video_id>', methods=['PUT'])
def update_videos(video_id):

    if not request.is_json:
        return {"error": "Content-Type must be application/json"}, 415

    data = request.get_json()

    course_id = data.get('course_id')
    title = data.get('title')
    youtube_url = data.get('youtube_url')
    description = data.get('description')

    if course_id is None or title is None:
        return {"error": "Missing required fields"}, 400

    query = f"""
    UPDATE videos
    SET course_id = {course_id},
        title = '{title}',
        youtube_url = '{youtube_url}',
        description = '{description}'
    WHERE video_id = {video_id};
    """

    executeQuery(query=query)

    return {
        "message": "video is updated successfully",
        "video_id": video_id
    }, 200





@server.route('/video/<int:video_id>', methods=['DELETE'])
def delete_videos( video_id):

    # create a query
    query = f"delete from videos where video_id = '{video_id}';"
    # execute the query
    executeQuery(query=query)

    return {
        "message":"video is deleted successfully",
        "video_id": video_id
    }

if __name__ == '__main__':
    server.run(host='0.0.0.0', port=4000, debug=True)