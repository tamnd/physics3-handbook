---
title: Lưu giữ lịch sử
source: content/F5-computational-physics/01-go-for-physicists/06-gop-version-control.md
source_hash: "f0379e44"
translator: agent
reviewed_by: ""
---

Lệnh cập nhật bị đảo của @sec:gop-debugging đến từ một lần sửa. Ai tìm ra một lỗi như vậy cũng muốn biết lần sửa nào đã gây ra nó và mã trông thế nào trước đó. Một hệ quản lí phiên bản giữ mọi phiên bản của mọi tệp, cùng lí do của từng thay đổi. Sách này dùng git, hệ được dùng rộng rãi nhất.

## Commit và phần khác biệt

Lệnh `git init` biến một thư mục thành một kho. Một **commit** là một ảnh chụp các tệp kèm một lời nhắn, một tác giả, một thời điểm và một mã băm làm tên cho nó. Sau một lần sửa, `git add fall.go` đánh dấu tệp cho commit tiếp theo, và `git commit -m "fall: land inside the last step"` tạo commit đó. Lệnh `git log --oneline` liệt kê các commit, mới nhất trước, bằng bảy chữ số đầu của mã băm.

Lệnh `git diff` cho thấy những gì đã đổi từ commit gần nhất, từng dòng một. Với lệnh cập nhật bị đảo của phiên bản C, nó in ra

```text
@@ -31,11 +31,12 @@ func Land(h, g, dt float64) float64 {
     // region euler
     t, y, v := 0.0, h, 0.0
     for {
-        next := y + v*dt // the old velocity moves the ball
+        v -= g * dt // the new velocity moves the ball
+        next := y + v*dt
         if next <= 0 {
             return t - y/v // the ground is reached inside this step
         }
-        t, y, v = t+dt, next, v-g*dt
+        t, y = t+dt, next
     }
     // endregion
 }
```

Một dòng bắt đầu bằng `-` đã bị xoá, còn một dòng bắt đầu bằng `+` đã được thêm vào. Dòng đầu cho biết vị trí: 11 dòng từ dòng 31 đã thành 12 dòng. Hãy đọc phần khác biệt trước mỗi commit. Đó là cơ hội rẻ cuối cùng để thấy một thay đổi ngoài ý muốn.

Một commit nên chứa một thay đổi và nói vì sao. Lời nhắn "fall: move the velocity update" gọi tên thay đổi. Lời nhắn "fix" không gọi tên gì cả, và một năm sau không ai biết nó đã sửa cái gì. Hãy chạy các phép kiểm thử trước mỗi commit, để mọi commit trong lịch sử đều qua được chúng.

Một **nhánh** là một dãy commit có thể phát triển tách khỏi dãy chính. Lệnh `git switch -c midpoint` mở một nhánh để thử, chẳng hạn một phương pháp bước mới. Nếu thử thành công và các phép kiểm thử của nó qua được, `git merge` đưa nó vào dãy chính. Nếu không, nhánh bị xoá và dãy chính không bao giờ thấy nó.

## Tìm commit đã làm hỏng một phép kiểm thử

Giả sử các phép kiểm thử qua được ở commit gắn nhãn `v1`, và thất bại 99 commit sau đó. Một trong 99 commit ấy đã mang lỗi vào. Thử từng commit một cần tới 98 lần chạy. Lệnh `git bisect` tìm ra nó bằng cách chia đôi. Nó lấy ra commit ở giữa các commit còn nghi ngờ và chạy phép kiểm thử ở đó. Nếu phép kiểm thử qua được, lỗi đến sau; nếu nó thất bại, lỗi đến ở commit đó hoặc sớm hơn. Mỗi lần chạy chia đôi số commit còn nghi ngờ.

Lệnh `git bisect run` tự làm các lần chạy. Nó nhận một lệnh thoát với mã 0 cho một commit tốt và với mã khác cho một commit hỏng, như `go test`:

```text
$ git bisect start HEAD v1
Bisecting: 49 revisions left to test after this (roughly 6 steps)
[bb741064339c614e5a18f8ad94d1e247875ef2d5] commit 50
$ git bisect run go test ./...
running 'go' 'test' './...'
Bisecting: 24 revisions left to test after this (roughly 5 steps)
[978aaac2321d214d0beb760faac686e3ff32f673] commit 75
```

Đây là những dòng đầu từ một kho nhỏ được tạo cho mục đích này. Lịch sử của nó có 100 commit, và commit 64 đã đảo hai lệnh cập nhật của `Land`. Lần tìm đã thử các commit 50, 75, 62, 68, 65, 64 và 63, theo thứ tự đó. Sau đó nó in mã băm của commit 64 và dòng chữ `is the first bad commit`, kèm lời nhắn và các tệp của commit đó. @fig:gop-bisect vẽ bảy lần chạy. Lệnh `git bisect reset` quay về chỗ lần tìm bắt đầu.

::: figure fig:gop-bisect {fig=f5-01-bisect width=1 interactive=gop-bisect}
Một lịch sử 100 commit, cũ nhất ở bên trái. Commit 1 đã biết là qua được, commit 100 đã biết là thất bại. Mỗi hàng là một lần chạy của `git bisect`, từ trên xuống. Thanh là khoảng các commit còn nghi ngờ, còn chấm là commit được thử. Bảy lần chạy thử các commit 50, 75, 62, 68, 65, 64 và 63. Chấm rỗng là qua được, chấm đặc là thất bại. Lần tìm kết thúc ở commit 64, commit đầu tiên thất bại.
:::

::: example ex:gop-bisect (Bảy lần thử trong 100 commit)
Các phép kiểm thử qua được ở commit 1 và thất bại ở commit 100. Phép chia đôi cần bao nhiêu lần chạy để tìm commit hỏng đầu tiên, và cách tìm từng commit một cần bao nhiêu?

*Các commit còn nghi ngờ.* Bất kì commit nào từ 2 đến 100 cũng có thể là commit hỏng đầu tiên, nên có $N = 99$ commit còn nghi ngờ.

*Chia đôi.* Mỗi lần chạy giữ lại nhiều nhất một nửa số đó, làm tròn lên. Sau $k$ lần chạy còn lại nhiều nhất $\lceil N/2^k \rceil$ commit. Còn lại một commit khi $2^k \ge N$, nên $k = \lceil \log_2 99 \rceil = 7$, vì $2^6 = 64$ và $2^7 = 128$.

*Từng commit một.* Thử các commit 2, 3, 4, cứ thế, sẽ dừng ở commit đầu tiên thất bại. Nếu đó là commit 100, lần tìm chạy 98 phép thử, vì commit 100 đã biết là thất bại.

Với một bộ kiểm thử chạy mười phút, phép chia đôi mất 70 phút còn cách tìm chậm mất tới 16 giờ. Với 1000 commit, phép chia đôi cần 10 lần chạy.
:::

Phép chia đôi dựa trên ba điều kiện. Lỗi phải vào ở một commit và ở lại trong mọi commit sau đó. Phép kiểm thử phải cho cùng một kết luận mỗi lần chạy trên cùng một commit. Và mọi commit phải biên dịch được. Một phép kiểm thử thất bại ngẫu nhiên sẽ đẩy lần tìm đi sai hướng, còn một lỗi lúc có lúc không thì không có commit đầu tiên. Một commit không biên dịch được thì được bỏ qua bằng `git bisect skip`, hoặc bằng một tập lệnh thoát với mã 125. Bản chuyển động của @fig:gop-bisect cho bạn đặt độ dài lịch sử và commit hỏng đầu tiên. Rồi nó cho thấy các commit còn nghi ngờ sau mỗi lần chạy. Nó thử commit ở giữa, làm tròn xuống, nên với 100 commit nó thử 63 trước 64; git chọn ngược lại ở chỗ hoà đó.

## Những lần chạy lặp lại được

Một con số từ một chương trình chỉ kiểm tra được nếu lần chạy lặp lại được. Bốn thứ xác định một lần chạy: mã, công cụ, dữ liệu vào và các số ngẫu nhiên nếu có. Hãy ghi từng thứ kèm với kết quả.

- Mã được xác định bằng mã băm của commit, lấy từ `git rev-parse HEAD`. Một chương trình dựng bằng `go build` trong một kho mang theo mã băm đó, và `go version -m` in nó ra dưới tên `vcs.revision`.
- Công cụ được xác định bằng phiên bản Go. Dòng `go` của `go.mod` nêu phiên bản thấp nhất, còn `go version` nêu phiên bản đang dùng.
- Dữ liệu vào là các cờ và các tệp mà chương trình đã đọc. Một tệp được xác định bằng tổng kiểm tra của nó, như các bộ dữ liệu của sách này.
- Số ngẫu nhiên được xác định bằng hạt giống của chúng. Một bộ sinh tạo bằng `rand.New(rand.NewPCG(1, 2))` từ `math/rand/v2` cho cùng các số ở mọi lần chạy.

Phần đầu của một tệp kết quả là chỗ tự nhiên cho những thông tin này. Dù vậy, các chữ số cuối vẫn có thể khác nhau giữa hai loại bộ xử lí. Đặc tả của Go cho phép trình biên dịch gộp một phép nhân và một phép cộng thành một phép toán với một lần làm tròn. Trình biên dịch làm vậy với một số bộ xử lí và không làm với các bộ khác. Chương 2 cho thấy sự khác biệt đó có thể lớn tới đâu.

::: check chk:gop-history
1. Một lịch sử có 500 commit giữa một commit tốt và một commit hỏng, kể cả commit hỏng. `git bisect` cần bao nhiêu lần chạy?
2. Một phép kiểm thử thất bại một lần trong mười lần chạy trên cùng một commit. Điều gì sai khi `git bisect run` dùng nó?
3. Hãy nêu bốn thứ cần ghi lại để một lần chạy lặp lại được.
:::
