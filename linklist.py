class Node:
    def __init__ (self,d):
        self.data =d
        self.next=None
class linkedlist:
    def __init__(self):
        self.head=None
        def insertatend(self,x):
            newnode=Node(x)
            if self.head is None:
                self.head=newnode
                return
            curr=self.head
            while curr.next!=None:
                curr.next=newnode
            curr.next=newcode
        def printlist(self):
            curr=self.head
            while curr!=None:
                print(curr.data,end=" ")
                curr=curr.next
            print()
n=int(input("enter no of nodes:"))
l=linkedlist()
for i in range(n):
    x=int(input())
l.inserted(x)
l.printlist()