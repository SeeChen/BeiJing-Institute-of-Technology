package bit.minisys.minicc.semantic;

import java.util.LinkedHashMap;
import java.util.LinkedList;
import java.util.List;
import java.util.Map;

public class SymbolTable {
    public SymbolTable father;
    public Map<String, Object> items = new LinkedHashMap<>();
    public LinkedList index = new LinkedList();

    //添加符号表项
    public void addVar(String name, String type){
        var_item i = new var_item();
        i.name = name;
        i.type = type;
        System.out.println(name+type);
        i.arr_limit = null;
        items.put(name,i);
    }

    public void addVar(String name, String type, LinkedList limit){
        var_item i = new var_item();
        i.name = name;
        i.type = type;
        System.out.println(name+type);
        i.arr_limit = limit;
        items.put(name,i);
    }

    public void addfunc(String name, String type, LinkedList args){
        func_item f = new func_item();
        f.name = name;
        f.type = type;
        f.returnflag = false;
        f.args = args;
        items.put(name,f);
    }

    //检查符号表是否由该符号
    public boolean find_cur_item(String name){
        return this.items.containsKey(name);
    }

    //查找父-符号表是否有该符号
        public boolean find_parent_cur_item(String name){
        if(this.items.containsKey(name) == true){
            return true;
        }
        else{
            if(this.father == null){
                return false;
            }else{
                //反复查找父-符号表
                return this.father.find_parent_cur_item(name);
            }
        }
    }

    //获取变量的类型
    public String get_item_type(String name){
        if(items.containsKey(name)){
            var_item item = (var_item) this.items.get(name);
            String type = item.type;
            return type;

        }
        else{
            if(this.father == null){
                return null;
            }else{
                return this.father.get_item_type(name);
            }
        }
    }

    //获取某一数组的维数
    public LinkedList get_arr_limit(String name){
        if(items.containsKey(name)==true) {
            var_item i = (var_item) this.items.get(name);
            LinkedList linkedList = i.arr_limit;
            return linkedList;
        }
        else {
            if(this.father==null) {
                    return null;
                }
            else {
                return father.get_arr_limit(name);
            }
        }
    }

    public LinkedList get_func_args(String name){
        if(items.containsKey(name)==true) {
            return (LinkedList)((func_item)this.items.get(name)).args;
        }
        return null;
    }

}

class var_item{
    public String name;
    public String type;
    public LinkedList arr_limit = new LinkedList<>();
}

class func_item{
    public String name;
    public String type;
    public boolean returnflag;
    public LinkedList args = new LinkedList();
}
