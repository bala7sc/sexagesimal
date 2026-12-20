"""The class sxg(sec) should be used to get a sexagesimal number that is capable of performing arthemetic/comparison.

Imports; math
"""
import math

class sxg:
    """Sexagesimal number that is fully compatible with arithmetic and comparison.
    
    Performing an arithmetic operation on this number with an float or integer will only consider the real part of the float or integer, which will then be converted to seconds to be calculated.
    
    Attributes:
        real (int|float): the numbers value in second(s)
        
        deg (int): the numbers degree component
        min (int): the numbers minute component
        sec (int|float): the numbers seconds component
        
        tdeg (int|float): value in degree(s)
        tmin (int|float): value in minute(s)
        tsec (int|float): value in second(s)
        
    ClassMethods: called by sgx.{methodname}(...)
    
    fdeg(int|float): returns sgx number from degree(s)
    fmin(int|float): returns sgx number from minute(s)
    fsec(int|float): returns sgx number from second(s)
    fstr(str): returns sgx number from sgx string, where values are delimited by colons where the trailing value is considered second (1:5:2) would be considered as 1 degree, 5 minutes, and 2 seconds.
    """
    
    def __init__(self, sec : int|float=0, min : int|float=0, deg : int|float=0, *args, **kwargs)-> None:
        """Returns a sexagesimal number, input can be positive or negative.

        Args:
            sec (int|float, optional): input as seconds, automatically converts to degrees and minutes. Defaults to 0.
            min (int|float, optional): input as minutes Defaults to 0.
            deg (int|float, optional): input as degrees Defaults to 0.
        """

        
        self.real = sec + min*60 + deg*3600 + sum([x * (60 ** y) for x, y in zip(args,range(2,len(args)+2))]) + sum(x * (60 ** y) for x,y in zip((kwargs.get(*x) for x in zip((sec,min,deg),(0,0,0))), range(3)))

        
        self.__version__ = "1.0.0"
        self._i = 0


    @property
    def deg(self)-> int: return(int((self.real // 3600)))
    @property
    def min(self)-> int: return(int((self.real % 3600) // 60))
    @property
    def sec(self)-> int|float: return((self.real % 3600) % 60)
    
    @property
    def tdeg(self)-> int|float: return(self.real/3600)
    @property
    def tmin(self)-> int|float: return(self.real/60)
    @property
    def tsec(self)-> int|float: return(self.real)
    
    @deg.setter
    def deg(self,deg: int|float)-> None:
        self.real -= self.deg*3600
        self.real += deg*3600

    @min.setter
    def min(self,min: int|float)-> None:
        self.real -= self.min*60
        self.real += min*60

    @sec.setter
    def sec(self,sec: int|float)-> None:
        self.real -= self.sec
        self.real += sec
    
    @classmethod
    def fdeg(cls,deg: int|float)-> sxg:   return(sxg(deg=deg))
    @classmethod
    def fmin(cls,min: int|float)-> sxg:   return(sxg(min=min))
    @classmethod
    def fsec(cls,sec: int|float)-> sxg:   return(sxg(sec=sec))
    @classmethod
    def fstr(cls,sxgstr: str)-> sxg:
        """Returns a sexagesimal number with the given values

        Args:
            sxgstr (str): values delimited by colons where the trailing value is considered seconds.

        Returns:
            sxg: sexagesimal number
        """
        sxgstrsplit = sxgstr.split(":")
        return(sxg(sum(x * (60 ** y) for x, y in zip(tuple(map(int,sxgstrsplit)),range(len(sxgstrsplit))[::-1]))))

    def __str__(self):  return(f"{self.deg}°{self.min}\'{self.sec}\"")
    __repr__ = __str__
    
    
    def __eq__(self, other)-> bool: return(self.real == other.real)
    def __ne__(self, other)-> bool: return(self.real != other.real)
    def __lt__(self, other)-> bool: return(self.real < other.real)
    def __gt__(self, other)-> bool: return(self.real > other.real)
    def __le__(self, other)-> bool: return(self.real <= other.real)
    def __ge__(self, other)-> bool: return(self.real >= other.real)


    
    def __add__(self, other)-> sxg:   return(sxg(self.real + other.real))
    __radd__ = __add__
    def __iadd__(self, other)-> sxg:
        self.real += other.real
        return(self)
    
    def __sub__(self, other)-> sxg:   return(sxg(self.real - other.real))
    def __rsub__(self, other)-> sxg:  return(sxg(other.real - self.real))
    def __isub__(self, other)-> sxg:
        self.real -= other.real
        return(self)
    
    def __mul__(self, other)-> sxg:   return(sxg(self.real * other.real))
    __rmul__ = __mul__
    def __imul__(self, other)-> sxg:
        self.real *= other.real
        return(self)
    
    def __truediv__(self, other)-> sxg:   return(sxg(self.real / other.real))
    def __rtruediv__(self, other)-> sxg:  return(sxg(other.real / self.real))
    def __itruediv__(self, other)-> sxg:
        self.real /= other.real
        return(self)
    
    def __mod__(self, other)-> sxg:   return(sxg(self.real % other.real))
    def __rmod__(self, other)-> sxg:  return(sxg(other.real % self.real))
    def __imod__(self, other)-> sxg:
        self.real %= other.real
        return(self)
    
    def __floordiv__(self, other)-> sxg:  return(sxg(self.real // other.real))
    def __rfloordiv__(self, other)-> sxg: return(sxg(other.real // self.real))
    def __ifloordiv__(self, other)-> sxg:
        self.real //= other.real
        return(self)
    
    def __pow__(self, other)-> sxg:   return(sxg(self.real ** other.real))
    def __rpow__(self, other)-> sxg:   return(sxg(other.real ** self.real))
    def __ipow__(self, other)-> sxg:
        self.real **= other.real
        return(self)

    def __divmod__(self, other)-> tuple:    return(tuple(sxg(x) for x in divmod(self.real, other.real)))
    def __rdivmod__(self, other)-> tuple:   return(tuple(sxg(x) for x in divmod(other.real, self.real)))
    def __abs__(self)-> sxg:  return(sxg(abs(self.real)))

    def __round__(self, order:int=0)-> sxg:
        """Rounds to the given order, where if the order is 1 it rounds to the nearest second, and if two the nearest minute.

        Args:
            order (int, optional): the order to round to. Defaults to 0.

        Returns:
            sxg: sexagesimal number
        """
        order = abs(order)
        m = (60 ** order)
        div,mod = divmod(self.real,m)
        return(sxg(div*m + m if mod > m/2 else 0))
    
    def __trunc__(self)-> sxg:  return(sxg(math.trunc(self.real)))
    def __floor__(self) -> sxg: return(sxg(math.floor(self.real)))
    def __ceil__(self)-> sxg: return(sxg(math.ceil(self.real) + 1))
    
    def __neg__(self)-> sxg: return(sxg(-self.real))
    def __pos__(self)-> sxg: return(sxg(+self.real))
    def __invert__(self)-> sxg: return(sxg(~int(self.real)))
    
    def __iter__(self)-> sxg: return(self)
    
    def __next__(self)-> int|float|None:
        self._i +=1
        match self._i:
            case 1: return(self.deg)
            case 2: return(self.min)
            case 3: return(self.sec)
            case 4:
                self._i = 0
                raise(StopIteration)
            
    def __reversed__(self)-> sxg: return(sxg(self.deg,self.min,self.sec))
    
    def __int__(self): return(int(self.real))
    def __float__(self): return(float(self.real))
    
    def __getitem__(self, key: int):
        return(list(self)[key])
        
    def __format__(self, format_spec: str) -> str:
        """Replaces all occurances of keys with the corresponding value.
        
        Keys:
        %d: degree(s) component
        %m: minute(s) component
        %s: second(s) component
        %td: value in degree(s)
        %tm: value in minutes(s)
        %ts: value in second(s)
        %r: real value, equivalent to value in second(s)

        Returns:
            str: formatted string
        """
        format_spec = format_spec.replace("%d",str(self.deg))
        format_spec = format_spec.replace("%m",str(self.min))
        format_spec = format_spec.replace("%s",str(self.sec))
        format_spec = format_spec.replace("%td",str(self.tdeg))
        format_spec = format_spec.replace("%tm",str(self.tmin))
        format_spec = format_spec.replace("%ts",str(self.tsec))
        format_spec = format_spec.replace("%r",str(self.real))
        return(format_spec)