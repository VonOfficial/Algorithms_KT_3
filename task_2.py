# 1
m = []
m.append('x')  # push
m.append('y')  # push
m.pop()        # pop
m.append('z')  # push
result = m[-1]  # peek
print(result)  # 'z'

# 2
q = ['hello', 'dog', 3]
q.pop(0)  # dequeue - удаляем 'hello'
print(q)  # ['dog', 3]