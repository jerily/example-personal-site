proc ::app::home {request params user} {
    set sections [widget collect {blog/recent_posts {limit 3} posts} {wiki/view_folder {path /} notes}]
    return [render home.jinja {title {S Home}} -widgets $sections]
}
