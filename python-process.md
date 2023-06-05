```
with tempfile.TemporaryFile() as fp:    
  fp.write(contents)    
  fp.write(of)    
  fp.write(email)    
  fp.flush()    
  fp.seek(0)    
  proc = Popen(["sendmail"], stdin=fp)    
  result = proc.poll()
In fact, in this case, you can even use the check_callfunction.
with tempfile.TemporaryFile() as fp:    
  fp.write(contents)    
  fp.write(of)    
  fp.write(email)    
  fp.flush()    
  fp.seek(0)    
  check_call(["sendmail"], stdin=fp)If


```