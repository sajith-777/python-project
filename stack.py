stack=[]
stack.append(10)
stack.append(20)
stack.append(30)
print(stack[-1])
print(stack.pop())
print(stack)


l="hello"
stack=list(l)
result=" "
while stack:
    result+=stack.pop()
print (result)
#implementing stack using queues
import queue
st=queue.LifoQueue()
st.put(10)
st.put(20)
st.put(30)
print(st.get())
print(st.queue)

from collections import deque
dq=deque()
dq.append(10)
dq.append(20)
dq.append(30)
dq.appendleft(40)
print (dq)
print (dq.pop())
print (dq.popleft())
