// Exercises 1001 and 1002. Use the same seven input rows for both.
// 练习 1001 与 1002 使用同一组七行输入。
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <utility>
#include <vector>

struct Arc {
    int to, weight, next;
};

int main() {
    std::ifstream in("weighted.txt");
    int n, count;
    if (!(in >> n >> count) || n < 1 || n > 1000 || count < 0 || count > 100000) {
        std::cerr << "Check weighted.txt / 请检查输入文件\n";
        return 1;
    }
    std::vector<std::vector<std::pair<int, int>>> undirected(n);
    std::vector<int> head(n, -1);
    std::vector<Arc> arcs;
    for (int i = 0; i < count; ++i) {
        int u, v, w;
        if (!(in >> u >> v >> w) || u < 0 || u >= n || v < 0 || v >= n) {
            std::cerr << "Invalid edge / 边无效: " << i + 1 << '\n';
            return 1;
        }
        // 1001: retain parallel edges. / 保留重边。
        undirected[u].emplace_back(v, w);
        undirected[v].emplace_back(u, w);
        // 1002: insert at the head of the outgoing list. / 在出边表头插入。
        arcs.push_back({v, w, head[u]});
        head[u] = i;
    }

    int entries = 0, outgoing = 0;
    for (int u = 0; u < n; ++u) {
        std::cout << u << "  1001:";
        for (const auto& e : undirected[u]) {
            std::cout << " (" << e.first << "," << e.second << ")";
            ++entries;
        }
        std::cout << "  1002:";
        for (int j = head[u]; j != -1; j = arcs[j].next) {
            std::cout << " (" << arcs[j].to << "," << arcs[j].weight << ")";
            ++outgoing;
        }
        std::cout << '\n';
    }
    if (outgoing != count || entries != 2 * count) {
        throw std::logic_error("Wrong edge count / 边数有误");
    }
    std::cout << "1001: " << entries << " | 1002: " << outgoing << '\n';
}
