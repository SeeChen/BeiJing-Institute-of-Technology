package bit.minisys.minicc.icgen;

import bit.minisys.minicc.parser.ast.ASTNode;
import bit.minisys.minicc.parser.ast.ASTVisitor;

// Temporary value / 临时变量
public class TemporaryValue extends ASTNode{

	public enum tmpType
	{
		MEMORY,
		ADDR,
		EBX,
	}

	public Integer id;
	public tmpType actType;	//直接内存变量memory还是间接内存变量addr

	public String name() {
		return "%"+id;
	}
	@Override
	public void accept(ASTVisitor visitor) throws Exception {

	}
	public TemporaryValue(Integer id) {
		super("TemporaryValue");
		this.id = id;
		actType = tmpType.MEMORY;
	}
	public TemporaryValue(String type) {
		super(type);
	}
}
