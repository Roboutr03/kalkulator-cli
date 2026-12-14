"""Kalkulator CLI sederhana: python3 kalkulator.py 12 + 8"""
import operator, sys
OPS={"+":operator.add,"-":operator.sub,"*":operator.mul,"/":operator.truediv,"**":operator.pow,"%":operator.mod}
def hitung(a,op,b):
    if op not in OPS: raise ValueError(f"Operator tidak dikenal: {op}")
    if op in ("/","%") and b==0: raise ValueError("Tidak bisa dibagi nol")
    return OPS[op](a,b)
if __name__=="__main__":
    if len(sys.argv)!=4: print("Pakai: python3 kalkulator.py <angka> <+|-|*|/|**|%> <angka>"); raise SystemExit(1)
    print(hitung(float(sys.argv[1]),sys.argv[2],float(sys.argv[3])))
