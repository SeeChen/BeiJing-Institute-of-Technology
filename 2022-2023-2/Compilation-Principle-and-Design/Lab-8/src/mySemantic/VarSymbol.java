package mySemantic;

import java.util.ArrayList;

public class VarSymbol extends Symbol{

    public VarSymbol()
    {
        specifiers = new ArrayList<>();
        this.sType = SymbolType.VAR;
    }
}
