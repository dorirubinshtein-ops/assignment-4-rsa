vars= []
class number:
    def __init__(self,name):
        if name in vars:
            raise Exception("already exists ")
        self.name= name
        self.val=0
        vars.append(self)
    def get_val(self):
        return self.val
    def get_name(self):
        return self.name
    def check_type(self):
        if type(self.val)!=int:
            raise Exception("unknown type")


class string:
    def __init__(self,name):
        if name in vars:
            raise Exception("already exists")
        self.name=name
        self.val=""
        vars.append(self)
    def get_val(self):
        return self.val
    def get_name(self):
        return  self.name
    def check_type(self):
        if type(self.val!=str):
            raise Exception("unknown type")
def create(name,type):
    for obj in vars:
        if obj.get_name()==name:
            raise Exception(name+" already exists")
    if(name in vars):
        raise Exception("error name already exists")
    if type == "int":
        number(name)
    elif type == "string":
        string(name)
    else:
        raise Exception("unknown type")
def pr(name):
    for i in range(len(vars)):
        if vars[i].get_name()==name:
            print(vars[i].get_val())
            return
    raise Exception("No such variable as "+ name)
def check_type(name):
    for i in range(len(vars)):
        if vars[i].get_name()==name:
            return type(vars[i].get_val())
    raise Exception("error check type")
def check_value(name):
    for i in range(len(vars)):
        if vars[i].get_name()==name:
            return vars[i].get_val()
    raise Exception("error check value")
def find_obj(name):
    for i in range(len(vars)):
        if vars[i].get_name() == name:
            return vars[i]
    raise Exception("error name does not exist")
def vars_to_val(expression):
    final=[]
    expression=[' '.join(expression)];
    if not ('*' in expression[0] or '+' in expression[0] or '-' in expression[0] or '/' in expression[0]):
        pass
    else:
        expression=[''.join(expression[0].split(" "))]
        op =""
        for word in expression[0]:
            if word in ("*","/","-","+"):
                op=word
        expression=expression[0].split(op)
        expression.insert(1,op)
    for word in expression:
        if word in ("*","/","-","+"):
            final.append(word)
        elif word[0]=="\"":
            final.append(word[1:-1:])
        elif is_valid_integer(word):
            final.append(int(word))
        else:
            v=check_value(word)
            final.append(v)
    return final
def is_valid_integer(value):
    if value.startswith('-'):
        return value[1:].isdigit()
    return value.isdigit()
def set_value(name,expression):
    expression=vars_to_val(expression)
    for i,value in enumerate(expression):
        if i!=1  and check_type(name)!=type(value):
            raise Exception("error set value")
    if len(expression)==1:
        expression=expression[0]
    elif expression[1]=="+":
        expression=expression[0]+expression[2]
    elif expression[1] == "*":
        expression = expression[0] * expression[2]
    elif expression[1]=="/":
        expression=expression[0]//expression[2]
    elif expression[1]=="-":
        expression=expression[0]-expression[2]
    find_obj(name).val = expression

def main(path):
    f = open(path,"r")
    for index,line in enumerate(f):
        words= line.split()
        if len(words) ==0:
            continue
        if(len(words)==1):
            raise Exception("unknown")
        elif words[0]=="var":
            create(words[1],words[2])
        elif words[0]=="print":
            pr(words[1])
        elif words[1] =="=":
            set_value(words[0],words[2:])
        else:
            raise Exception("wtf is this "+ ' '.join(words))
if __name__ == "__main__":
    main("source8")