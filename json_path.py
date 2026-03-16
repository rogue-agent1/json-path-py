#!/usr/bin/env python3
"""JSONPath query evaluator."""
import re
def jsonpath(data,path):
    parts=path.replace("$","").split(".")
    results=[data]
    for part in parts:
        if not part:continue
        new=[]
        m=re.match(r"(\w+)\[(\d+)\]",part)
        if m:
            key,idx=m[1],int(m[2])
            for r in results:
                if isinstance(r,dict) and key in r and isinstance(r[key],list):new.append(r[key][idx])
        else:
            for r in results:
                if isinstance(r,dict) and part in r:new.append(r[part])
        results=new
    return results
