// C++11. Run in the folder with graph.txt and maze.txt.
// 请在含 graph.txt 和 maze.txt 的目录中运行。
#include <algorithm>
#include <fstream>
#include <iostream>
#include <queue>
#include <stdexcept>
#include <string>
#include <vector>
using Graph = std::vector<std::vector<int>>;

int breadth(const Graph& adj, int start, int goal) {
    std::vector<int> depth(adj.size(), -1);
    std::queue<int> q;
    depth[start] = 0;
    q.push(start);
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        if (u == goal) return depth[u];
        for (int v : adj[u]) {
            if (depth[v] != -1) continue;
            depth[v] = depth[u] + 1;
            q.push(v);
        }
    }
    return -1;  // Unreachable / 不可达
}

// Try simple paths on this small graph only. / 仅在小图上枚举简单路径。
void depth_first(const Graph& adj, int u, int end, int length,
                 std::vector<bool>& used, int& best) {
    if (length >= best) return;
    if (u == end) {
        best = length;
        return;
    }
    used[u] = true;
    for (int v : adj[u]) {
        if (!used[v]) depth_first(adj, v, end, length + 1, used, best);
    }
    used[u] = false;  // Backtrack / 回溯
}

int main() {
    std::ifstream graph("graph.txt"), maze("maze.txt");
    int n, m;
    if (!(graph >> n >> m) || n != 9 || m < 0 || m > 36)
        throw std::runtime_error("Invalid graph header");
    Graph edges(n + 1);
    for (int i = 0; i < m; ++i) {
        int a, b;
        if (!(graph >> a >> b) || a < 1 || b < 1 || a > n || b > n)
            throw std::runtime_error("Invalid edge");
        edges[a].push_back(b);
        edges[b].push_back(a);
    }
    std::vector<bool> used(n + 1);
    int best = n;
    depth_first(edges, 1, 9, 0, used, best);
    if (best == n) best = -1;
    int via_queue = breadth(edges, 1, 9);
    if (via_queue != best) return 1;
    std::cout << "Graph DFS = BFS = " << best << "\n";

    int h, w;
    if (!(maze >> h >> w) || h < 1 || w < 1 || h > 100 || w > 100)
        throw std::runtime_error("Invalid maze header");
    std::vector<std::string> grid(h);
    for (auto& row : grid) {
        if (!(maze >> row) || static_cast<int>(row.size()) != w)
            throw std::runtime_error("Invalid row");
    }
    const int dy[] = {0, 0, 1, -1}, dx[] = {1, -1, 0, 0};
    Graph cells(h*w);
    int start = -1, finish = -1;
    for (int y = 0; y < h; ++y) {
        for (int x = 0; x < w; ++x) {
            if (grid[y][x] == '#') continue;
            int u = y*w + x;
            if (grid[y][x] == 'S') start = u;
            if (grid[y][x] == 'F') finish = u;
            for (int k = 0; k < 4; ++k) {
                int i = y + dy[k], j = x + dx[k];
                if (i >= 0 && i < h && j >= 0 && j < w && grid[i][j] != '#')
                    cells[u].push_back(i*w + j);
            }
        }
    }
    if (start < 0 || finish < 0) throw std::runtime_error("Missing S or F");
    std::cout << "Maze BFS = " << breadth(cells, start, finish) << "\n";
}
