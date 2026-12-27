package bit.minisys.minicc;

import bit.minisys.minicc.icgen.internal.IRBuilder;

public class MiniCCCfg {

	public static String MINICC_PP_INPUT_EXT = ".c";
	public static String MINICC_PP_OUTPUT_EXT = ".pp.c";
	// input and output for MiniCCScanner
	public static String MINICC_SCANNER_INPUT_EXT = ".pp.c";
	public static String MINICC_SCANNER_OUTPUT_EXT = ".tokens";
	// input and output for MiniCCParser
	public static String MINICC_PARSER_INPUT_EXT = ".tokens";
	public static String MINICC_PARSER_OUTPUT_EXT = ".ast.json";
	// input and output for MiniCCSemantic
	public static String MINICC_SEMANTIC_INPUT_EXT = ".tree";// Syntax tree / 语法树
	public static String MINICC_SEMANTIC_OUTPUT_EXT = ".tree2.xml";// Result of semantic analysis / 语义分析结果
	// input and output for MiniCCICGen
	public static String MINICC_ICGEN_INPUT_EXT = ".tree2.xml";// Syntax tree / 语法树
	public static String MINICC_ICGEN_OUTPUT_EXT = ".ic.txt";// Quadruples / 四元式列表
	// input and output for MiniCCOpt
	public static String MINICC_OPT_INPUT_EXT = ".ic.xml";// Intermediate code / 中间代码
	public static String MINICC_OPT_OUTPUT_EXT = ".ic2.xml";// Optimized code / 优化后的中间代码
	// input and output for MiniCCCodeGen
	public static String MINICC_CODEGEN_INPUT_EXT = ".ic2.xml";// Intermediate code / 中间代码
	public static String MINICC_CODEGEN_OUTPUT_EXT = ".code.s";// Assembly output / 汇编输出
	// input and output for simulator
	public static String MINICC_ASSEMBLER_INPUT_EXT = ".code.s";// Target code / 目标代码

	//structure for config.xml
	public String type;
	public String path;
	public String skip;
	public String target;
	public String ra;
	public String headless;
}
