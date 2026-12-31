package bit.minisys.minicc;

import MyCGrammer.MyCGrammerLexer;
import MyCGrammer.MyCGrammerParser;
import bit.minisys.minicc.scanner.MyScanner;
import org.antlr.v4.runtime.CharStreams;
import org.antlr.v4.runtime.CommonTokenStream;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;

public class MyMiniCompiler {
    public static void main(String[] args) throws IOException {
        // Run in Lab-3 or supply an input file. / 在实验三目录运行，或指定输入文件。
        Path input = Paths.get(args.length > 0 ? args[0] : "1.c");
        Path output = Paths.get(args.length > 1 ? args[1] : input.getFileName() + ".tokens");
        if (Files.exists(output)) {
            throw new IOException("Choose a new output file / 请另选输出文件: " + output);
        }
        MyCGrammerLexer lexer = new MyCGrammerLexer(CharStreams.fromPath(input));
        CommonTokenStream tokens = new CommonTokenStream(lexer);
        MyCGrammerParser parser = new MyCGrammerParser(tokens);
        parser.compilationUnit();
        new MyScanner(output.toString(), tokens);
    }
}
