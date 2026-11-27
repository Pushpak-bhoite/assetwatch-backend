# It's just a implementation 
class Node:
  def __init__(self, data):
    self.data = data
    self.left = None 
    self.right = None 

class BTS:
  def __init__(self):
    self.root = None

  def insert(self, data):
    new_node = Node(data)

    if self.root is None:
      self.root = new_node
      return

    current = self.root 

    while True:
      
      if data < current.data:
        if current.left is None :
          current.left = new_node
          break
        current = current.left
      
      elif data > current.data:
        if current.right is None:
          current.right = new_node
          break
        current = current.right

      else :
        break

  def inorder_traversal(self, node):
    if node is None:
      return 

    self.inorder_traversal(node.left)
    print(node.data)
    self.inorder_traversal(node.right)
# left root right
  def search(self, data):
    current = self.root
    while current: #u can do - current is not None
      
      if current.data == data:
        return current.data
      if  data < current.data  :
        current = current.left
      else :
        current = current.right
      # print(current.data)
    return False
      
    
bts = BTS()
bts = BTS()
for i in [10,5,20,15,30,40,2, 3]:
  bts.insert(i)
  
print(bts.root.data)
# bts.inorder_traversal(bts.root)
print("find->", bts.search(12))

def pre_order(root):
  if root is None:
    return 

  print(root.data)
  pre_order(root.left)
  pre_order(root.right)

pre_order(bts.root)