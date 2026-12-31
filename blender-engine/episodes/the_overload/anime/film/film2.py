# THE OVERLOAD, 5.6 - 40 s. python3 film2.py bake | check | bench out.jpg a b step cols [front|side] | strip out.jpg a b step cols | film out.mp4 a b fps W
import sys,os;ARGV=sys.argv[:];src=open('open1.py').read().split("if __name__")[0];sys.argv=['x','-'];exec(src);sys.argv=ARGV
exec(open('film2_core.py').read());exec(open('film2_cast.py').read())
for f_ in('film2_brant.py','film2_shots.py','film2_view.py'):
    if os.path.exists(f_):exec(open(f_).read())
if __name__=='__main__' and len(sys.argv)>1:main2(sys.argv[1:])
