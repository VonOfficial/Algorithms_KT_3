def find_last_child(n, children):
    queue = children.copy() 
    
    while len(queue) > 1:
        for _ in range(n - 1):
            queue.append(queue.pop(0)) 
        queue.pop(0) 
    
    return queue[0]