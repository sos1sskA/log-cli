def create_level_filter(level):
    level_list = []
    if level == "ERROR":
        level_list.insert(0, level)
    elif level == "WARNING":
        for i in level_list:
            while i == "ERROR":
                i += 1
            level_list.insert(i, level)
    else:
        level_list.append(level)

def create_status_filter(status_code):
    pass

def create_path_filter(path_pattern):
    pass

def create_pipeline(filters):
    pass
