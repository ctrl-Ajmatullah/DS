
class Node:
    def __init__(self, val = None):
        self.val = val
        self.next = None
        
    def isEmpty(self):
        if self.val == None:
            return True
        return False
    
    def append(self,v):
        if self.isEmpty():
            self.val = v   
        elif self.next == None:
            self.next = Node(v)
        else:
            self.next.append(v)
        return
    
    def insert(self,v):
        if self.isEmpty():
            self.val = v
            return
        
        newnode = Node(v)
        
        (self.val, newnode.val) = (newnode.val,self.val)
        (self.next,newnode.next) = (newnode,self.next)
        
        return 
    
    def delete(self,v):
        if self.isEmpty():
            return
        
        if self.val == v:
            self.val = None
            
            if self.next != None:
                self.val = self.next.val
                self.next = self.next.next
            return
        else:
            if self.next != None:
                self.next.delete(v)
                if self.next.val == None:
                    self.next = None
        return
    
        
    
        
l1 = Node()
print(l1.isEmpty())
l2 = Node(10)
print(l2.isEmpty())