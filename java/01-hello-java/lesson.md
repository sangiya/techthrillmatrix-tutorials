# Your first Java program

## Learning goal
Install or locate JDK 21, compile Main.java and understand the difference between source code and bytecode. No programming experience required.

## Narration
Today we're going to write a Java program that prints a message. Before opening an IDE, let's see what actually happens when Java runs your code. Open a terminal and type `java -version`, then `javac -version`. Both commands should be available. If javac is missing, check whether you installed a JDK and whether its bin directory is on your PATH.

Open Main.java. The class is named Main, so the file must be named Main.java. Inside it, the main method is the entry point for this example. The word static means Java can call the method without creating an instance of Main. The void return type means the method returns no value. The String array receives command-line arguments.

System.out.println writes a line to standard output. Change the message to your own greeting. Save the file and run `javac Main.java`. The compiler produces Main.class. Now run `java Main`. Notice that we use the class name, without the .class extension. The JVM loads the compiled class and executes its main method.

Java is a useful candidate for long-lived backend services where static typing, JVM tooling and mature libraries matter. For a tiny shell automation task, a shell script or Python may be simpler. We will compare these choices in later lessons.

## Demo and exercise
Run the original source and compare the output with `Hello TechThrillMatrix`. Change the greeting, compile again and run. Intentionally omit the semicolon, observe the compiler diagnostic, then restore it. Capture actual output during production; no execution is claimed here.

## Standalone Shorts
1. JDK versus JVM: the JDK supplies development tools including javac; the JVM executes bytecode. Show java and javac version commands. Explain why a missing compiler matters.
2. Why Main.java becomes Main.class: show the source, compile command and class file, then java Main. Explain portability depends on compatible runtime and dependencies.
3. Your first Java compiler error: remove the semicolon after println, compile, read the diagnostic, restore the semicolon and compile again. Use actual recorded output.

## Interview question
What is the difference between javac and java? javac compiles source to bytecode; java launches the runtime to execute the application.

## References
https://dev.java/learn/

Status: original draft; technical execution, source verification, narration recording and media review pending.
