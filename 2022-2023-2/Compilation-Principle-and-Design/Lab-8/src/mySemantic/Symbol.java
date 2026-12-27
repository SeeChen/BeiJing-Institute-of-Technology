package mySemantic;

import java.util.List;

/**
 * 符号记录
 * (返回类型) 标识符 符号类型
 */


public abstract class Symbol {
    enum SymbolType
    {
        VAR,
        ARRAY,
        FUNC
    }
    public List<String> specifiers; //类型
    public String id;   //对象标识符
    public SymbolType sType;
}
