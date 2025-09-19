text ='oaqampbao sx jia alcmh 1970r lj sfn lxo flrao px lx alcmsac oarsux fh ipcrj yasrjam, jia lmupcsjin elr rtfnsjjao jp jia xljspxlm ftcalt py rjlxolcor xfr    ypmmpesxu jia luaxwhr sxqsjljspx jp bcpbpra l wlxosolja ypc jia bcpjawjspx py raxrsjsqa, txwmlrrsysao amawjcpxsw upqacxnaxj oljl. sx 1976, lyjac wpxrtmjljspx esji jia xljspxlm rawtcsjh luaxwh xrl   , jia xfr ramawjao l rmsuijmh nposysao qacrspx rjcaxujiaxao lulsxrj osyyacaxjslm wchbjlxlmhrsr, ftj ealkaxao lulsxrj fctja-ypcwa ljjlwkr   , eiswi elr btfmsriao lr lx pyyswslm yaoaclm sxypcnljspx bcpwarrsxu rjlxolco ysbr  ypc jia txsjao rjljar sx 1977.'
new =""
alphabet_tuple = (
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w',
    'x', 'y', 'z'
)
cypher={'k':'k', "t":"u","x":"n","w":"c","m":"l","l":"a","r":"s","s":"i","y":"f","a":"e","o":"d","q":"v","b":"p","p":"o","j":"t","i":"h","c":"r","h":"y","f":"b","u":"g","n":"m",'e':'w'}
print(len(cypher))
for word in text:
    if word in alphabet_tuple and word not in cypher.keys():
        new+="*"+word
    elif(word not in cypher.keys()):
        new+=word
    else:new+=cypher[word]
print(new)
print(new.count("*"))
