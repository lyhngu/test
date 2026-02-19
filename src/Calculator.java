import java.util.Scanner;

/**
 * 简单计算器实现
 * 支持加减乘除和括号
 */
public class Calculator {
    private String expression;
    private int pos;
    private char currentChar;

    public Calculator() {
        this.pos = -1;
    }

    /**
     * 计算表达式的值
     * @param expression 数学表达式字符串
     * @return 计算结果
     * @throws IllegalArgumentException 当表达式格式错误时
     * @throws ArithmeticException 当除以零时
     */
    public double evaluate(String expression) {
        this.expression = expression.replaceAll("\\s+", ""); // 移除所有空格
        this.pos = -1;
        nextChar();
        double result = parseExpression();

        if (pos < this.expression.length()) {
            throw new IllegalArgumentException("表达式中有未预期的字符: " + currentChar);
        }

        return result;
    }

    /**
     * 读取下一个字符
     */
    private void nextChar() {
        pos++;
        currentChar = (pos < expression.length()) ? expression.charAt(pos) : '\0';
    }

    /**
     * 解析表达式（处理加法和减法）
     */
    private double parseExpression() {
        double result = parseTerm();

        while (true) {
            if (currentChar == '+') {
                nextChar();
                result += parseTerm();
            } else if (currentChar == '-') {
                nextChar();
                result -= parseTerm();
            } else {
                break;
            }
        }

        return result;
    }

    /**
     * 解析项（处理乘法和除法）
     */
    private double parseTerm() {
        double result = parseFactor();

        while (true) {
            if (currentChar == '*') {
                nextChar();
                result *= parseFactor();
            } else if (currentChar == '/') {
                nextChar();
                double divisor = parseFactor();
                if (divisor == 0) {
                    throw new ArithmeticException("除数不能为零");
                }
                result /= divisor;
            } else {
                break;
            }
        }

        return result;
    }

    /**
     * 解析因子（处理数字、括号和负号）
     */
    private double parseFactor() {
        // 处理正负号
        if (currentChar == '+') {
            nextChar();
            return parseFactor();
        }

        if (currentChar == '-') {
            nextChar();
            return -parseFactor();
        }

        double result;
        int startPos = pos;

        // 处理括号
        if (currentChar == '(') {
            nextChar();
            result = parseExpression();
            if (currentChar != ')') {
                throw new IllegalArgumentException("缺少右括号");
            }
            nextChar();
        }
        // 处理数字
        else if (Character.isDigit(currentChar) || currentChar == '.') {
            while (Character.isDigit(currentChar) || currentChar == '.') {
                nextChar();
            }
            String numberStr = expression.substring(startPos, pos);
            try {
                result = Double.parseDouble(numberStr);
            } catch (NumberFormatException e) {
                throw new IllegalArgumentException("无效的数字格式: " + numberStr);
            }
        } else {
            throw new IllegalArgumentException("未预期的字符: " + currentChar);
        }

        return result;
    }

    /**
     * 主程序入口
     */
    public static void main(String[] args) {
        Calculator calculator = new Calculator();
        Scanner scanner = new Scanner(System.in);

        System.out.println("==================================");
        System.out.println("      欢迎使用Java计算器");
        System.out.println("==================================");
        System.out.println("支持的操作: +, -, *, /, ()");
        System.out.println("输入 'exit' 或 'quit' 退出程序");
        System.out.println("==================================\n");

        while (true) {
            System.out.print("请输入表达式 > ");
            String input = scanner.nextLine().trim();

            // 检查退出命令
            if (input.equalsIgnoreCase("exit") || input.equalsIgnoreCase("quit")) {
                System.out.println("感谢使用，再见！");
                break;
            }

            // 跳过空行
            if (input.isEmpty()) {
                continue;
            }

            try {
                double result = calculator.evaluate(input);
                // 如果结果是整数，不显示小数部分
                if (result == (long) result) {
                    System.out.println("结果 = " + (long) result);
                } else {
                    System.out.println("结果 = " + result);
                }
            } catch (IllegalArgumentException e) {
                System.out.println("错误: " + e.getMessage());
            } catch (ArithmeticException e) {
                System.out.println("错误: " + e.getMessage());
            } catch (Exception e) {
                System.out.println("错误: 表达式计算失败 - " + e.getMessage());
            }

            System.out.println(); // 空行分隔
        }

        scanner.close();
    }
}
