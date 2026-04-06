# 1.Creating a LinkedList
class ListNode:
    def __init__(self,val,next=None):
        self.val = val
        self.next = None

node1 = ListNode(5)
node2 = ListNode(10)
node3 = ListNode(15)
node4 = ListNode(20)

node1.next = node2
node2.next = node3
node3.next = node4
node4.next = None
head = node1

# 2.Traversal
temp = head
while temp:
    print(temp.val)
    temp = temp.next

# 3.Insert a node at the beginning
node5 = ListNode(3)
temp = head
head = node5
head.next = temp

temporary = head
while temporary:
    print(temporary.val)
    temporary = temporary.next

# 4.Insert a node at the end 
temp = head
while temp.next:
    temp = temp.next
temp.next = ListNode(9)

temp1 = head
while temp1:
    print(temp1.val)
    temp1 = temp1.next

# 5.Insert node at certain value 
temp = head
while temp.next:
    if temp.val == 5:
        node5 = ListNode(11)
        next_node = temp.next
        temp.next = node5
        node5.next = next_node
        break
    temp = temp.next

temp2 = head
while temp2:
    print(temp2.val,"->"," ",end ="")
    temp2 = temp2.next
print("None")

# 6.Delete a value:
temp = head
while temp.next:
    if temp.next.val == 5:
        temp.next = temp.next.next
        break
    
    temp = temp.next

temp3 = head
while temp3:
    print(temp3.val,"->"," ",end ="")
    temp3 = temp3.next
print("None")