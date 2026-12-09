#In a community garden, a gardener keeps track of various plants. Each plant is represented by its ID
# in a linked list. The gardener notices that the plants are listed in reverse order and wants to swap the
# positions of two specific plants.

#Reverse and swap
#Class is used as we need memory in heap, using class we can make trees,graphs,linkedlists
#In class, linkedList has nodes and each nod has a value and next pointer

class Node: #blueprint of node
    def __init__(self,data):
        self.data=data
        self.next=None

def insert(head,data):
    newNode= Node(data)
    if head is None:
        head=newNode
        return newNode
    temp=head
    while temp.next: #is temp.ext =null?
        temp=temp.next
    temp.next=newNode
    return head

def reverse(head):
    prev=None
    curr=head
    while curr:
        nextNode=curr.next
        curr.next=prev
        prev=curr
        curr=nextNode
    return prev

def swapNodes(head,a,b):
    if a==b:
        return head
    nodeA=None
    nodeB=None
    temp=head
    while temp:
        if temp.data==a:
            nodeA=temp
        if temp.data==b:
            nodeB=temp
        temp=temp.next
    if nodeA and nodeB:
        nodeA.data,nodeB.data=nodeB.data,nodeA.data
    return head

