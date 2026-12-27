package mySemantic;

import java.util.ArrayList;
import java.util.List;

public class FuncSymbol extends VarSymbol {
    //specifiers 代表返回值
    public List<List<String>> params;
    public String funcType; //是函数申明还是函数定义
    public  FuncSymbol()
    {
        super();
        params = new ArrayList<>();
        this.sType = SymbolType.FUNC;
    }
}
