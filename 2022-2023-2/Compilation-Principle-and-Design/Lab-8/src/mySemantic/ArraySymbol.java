package mySemantic;

public class ArraySymbol extends VarSymbol{
    public int dimension;           //维度数

    public ArraySymbol()
    {
        super();
        this.sType = SymbolType.ARRAY;
    }
}
