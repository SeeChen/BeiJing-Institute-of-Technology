package bit.minisys.minicc.semantic;

import bit.minisys.minicc.parser.ast.ASTCompilationUnit;
import com.fasterxml.jackson.databind.ObjectMapper;

import java.io.File;

public class MySemantic implements IMiniCCSemantic {
    @Override
    public String run(String iFile) throws Exception{


        ObjectMapper mapper=new ObjectMapper();
        ASTCompilationUnit program=(ASTCompilationUnit)mapper.readValue(new File(iFile),ASTCompilationUnit.class);
        SymbolTable globaltable = new SymbolTable();
        SymbolTableVisitor visitor = new SymbolTableVisitor(globaltable);

        program.accept(visitor);

        System.out.println("4. Semantic finished!");

        return null;
    }

}
