// Java 8. Use the fictional examples below. / 使用下方虚构样例。
import java.time.LocalDate;
import java.util.Arrays;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;
import java.util.stream.Collectors;

public final class ReadingLog {
    static final class Entry {
        final LocalDate day;
        final String course;
        final int minutes;

        Entry(String line) {
            String[] fields = line.split(",", -1);
            if (fields.length != 3) throw new IllegalArgumentException("Expected three fields");
            day = LocalDate.parse(fields[0]);
            course = fields[1].trim();
            minutes = Integer.parseInt(fields[2]);
            if (course.isEmpty() || minutes <= 0 || minutes > 1440) {
                throw new IllegalArgumentException("Check course and duration");
            }
        }
    }

    // Include the first date and exclude the end date.
    // 统计区间含起始日，不含结束日。
    static Map<String, Integer> totals(List<String> rows, LocalDate first, LocalDate end) {
        if (!first.isBefore(end)) throw new IllegalArgumentException("Check dates");
        return rows.stream()
            .map(Entry::new)
            .filter(e -> !e.day.isBefore(first) && e.day.isBefore(end))
            .collect(Collectors.groupingBy(
                e -> e.course, TreeMap::new, Collectors.summingInt(e -> e.minutes)));
    }

    public static void main(String[] args) {
        LocalDate first = LocalDate.of(2021, 11, 1);
        LocalDate end = first.plusWeeks(1);
        List<String> data = Arrays.asList(
            "2021-10-31,Java,90", "2021-11-01,Java,20",
            "2021-11-02,Databases,15", "2021-11-07,Java,30",
            "2021-11-08,Databases,60"
        );
        Map<String, Integer> result = totals(data, first, end);
        if (result.size() != 2 || result.get("Java") != 50 || result.get("Databases") != 15) {
            throw new AssertionError(result);
        }
        try {
            new Entry("2021-11-03,Java,-5");
            throw new AssertionError("Negative duration accepted");
        } catch (IllegalArgumentException expected) {
            // Expected rejection. / 应当拒绝负时长。
        }
        result.forEach((name, total) -> System.out.println(name + " " + total + " min"));
    }
}
