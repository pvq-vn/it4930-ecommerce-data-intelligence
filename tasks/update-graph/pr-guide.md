# Tạo PR `update-graph` vào `main`

Nhánh local đã tạo từ main `7c89d4c` trong worktree riêng. Workspace gốc vẫn ở `update-graph-demo`. Không cần copy file giữa hai thư mục bằng tay.

## 1. Mở đúng nhánh và xem thay đổi

```bash
cd /tmp/it4930-update-graph
git branch --show-current
git status --short --branch
git log --oneline origin/main..HEAD
git diff --stat origin/main...HEAD
```

Nhánh phải là `update-graph`. Xem [manifest](file-manifest.json) để biết file được chọn/bỏ và [kết quả kiểm chứng](validation.md). Các commit đã được tách API/bundle, UI/test và tài liệu/chỉnh lý.

## 2. Push nhánh

```bash
git push -u origin update-graph
```

Lệnh này được để người dùng thực hiện cùng bước tạo PR. Không dùng force push. Nếu không có quyền push repository nhóm, push sang fork của bạn rồi chọn fork đó làm head; giữ base là `pvq-vn/it4930-ecommerce-data-intelligence:main`.

## 3. Tạo Draft PR

Sau khi push, mở [trang so sánh main với update-graph](https://github.com/pvq-vn/it4930-ecommerce-data-intelligence/compare/main...update-graph?expand=1). Chọn **base: main**, **compare: update-graph**; xem **Files changed**, điền tiêu đề và nội dung ở [pr-description.md](pr-description.md), rồi chọn **Create draft pull request**. Draft phù hợp vì walkthrough ba người thật vẫn chưa thực hiện. Đây là gate của kế hoạch dự án, không phải quy định mặc định của GitHub.

Nếu đã cài và đăng nhập GitHub CLI, có thể dùng:

```bash
gh pr create \
  --repo pvq-vn/it4930-ecommerce-data-intelligence \
  --base main \
  --head update-graph \
  --draft \
  --title "feat(tv4): integrate market opportunities and graph exploration" \
  --body-file tasks/update-graph/pr-description.md
```

Xem [GitHub Docs về tạo PR](https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/creating-a-pull-request) và [tài liệu gh pr create](https://cli.github.com/manual/gh_pr_create).

## 4. Review và merge

Nhờ đồng đội review phần TV4 và điểm tích hợp app sáu tab; hoàn thành [phiếu walkthrough](../../docs/evaluation_demo/walkthrough_validation.md) hoặc thống nhất rõ điều kiện nghiệm thu còn mở. Trong PR, ghi rõ lỗi NLP nền; không ghi toàn repository đã xanh.

Nếu main có commit mới trước lúc merge:

```bash
git fetch origin
git merge origin/main
```

Xử lý từng conflict, giữ các tab/phân hệ của main, chạy lại kiểm chứng bị ảnh hưởng theo [validation.md](validation.md), rồi `git push`. Khi review/kiểm tra bắt buộc đạt và người có quyền đồng ý, chuyển **Ready for review** và dùng nút merge theo phương thức repository cho phép. Không merge trực tiếp vào main ở local để thay thế review.

Nhánh nguồn `update-graph-demo` và các file untracked của workspace gốc được giữ nguyên. Code của nhánh mới nằm trong Git; nếu thư mục `/tmp` không còn sau khi khởi động lại, branch/commit vẫn tồn tại trong repository gốc và có thể checkout hoặc tạo worktree mới từ `update-graph`.
