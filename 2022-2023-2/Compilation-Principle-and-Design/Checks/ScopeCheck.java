package mySemantic;

// Run the original symbol tables without the rest of BIT-MiniCC.
// 仅运行原符号表，无需其余 BIT-MiniCC 模块。
import java.util.Arrays;
import java.util.LinkedList;

public final class ScopeCheck {
    private static void check(boolean passed, String operation) {
        if (!passed) throw new AssertionError(operation);
    }

    private static void lab6() {
        bit.minisys.minicc.semantic.SymbolTable outer =
            new bit.minisys.minicc.semantic.SymbolTable();
        bit.minisys.minicc.semantic.SymbolTable inner =
            new bit.minisys.minicc.semantic.SymbolTable();
        inner.father = outer;
        outer.addVar("x", "int");
        check(!inner.find_cur_item("x"), "local scope / 当前作用域");
        check(inner.find_parent_cur_item("x"), "parent scope / 父作用域");
        check("int".equals(inner.get_item_type("x")), "inherited type / 外层类型");
        inner.addVar("x", "float");
        check("float".equals(inner.get_item_type("x")), "shadowing / 遮蔽");
        check("int".equals(outer.get_item_type("x")), "outer type / 外层类型");
        check(inner.get_item_type("unknown") == null, "missing name / 未声明名称");
        outer.addVar("grid", "int", new LinkedList<Integer>(Arrays.asList(2, 3)));
        check(Arrays.asList(2, 3).equals(inner.get_arr_limit("grid")), "array / 数组");
        System.out.println("Lab 6 OK");
    }

    private static Symbol variable(String name) {
        Symbol item = new Symbol() {};
        item.id = name;
        item.sType = Symbol.SymbolType.VAR;
        return item;
    }

    private static void lab8() {
        SymbolTable table = new SymbolTable(SymbolTable.TYPE.LOCAL);
        Symbol x = variable("x"), y = variable("y"), z = variable("z");
        check(table.popLastOne() == null, "empty table / 空表");
        table.setLastOne(x);
        table.add(y);
        check(table.getSymbol("x") == x && table.getLastOne() == y, "lookup / 查找");
        table.setLastOne(z);
        check(table.getSymbol("y") == null, "replacement / 替换");
        check(table.popLastOne() == z && table.getLastOne() == x, "pop / 弹出");
        table.clear();
        check(table.getSymbol("x") == null && table.getLastOne() == null, "clear / 清空");
        System.out.println("Lab 8 OK");
    }

    public static void main(String[] args) {
        lab6();
        lab8();
    }
}
