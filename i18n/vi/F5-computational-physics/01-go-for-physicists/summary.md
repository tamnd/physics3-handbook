---
title: Tóm tắt
source: content/F5-computational-physics/01-go-for-physicists/summary.md
source_hash: "690c81c5"
translator: agent
reviewed_by: ""
---

- Một chương trình là một dụng cụ đo, và các con số của nó cần được kiểm tra. Tàu Mars Climate Orbiter bị mất năm 1999 vì một chương trình ghi xung lượng theo pound-lực giây còn một chương trình khác đọc chúng theo niutơn giây, chênh nhau 4,45 lần. Go được biên dịch, kiểm tra kiểu của mọi biến trước khi chương trình chạy, và có sẵn công cụ để chạy, kiểm thử và định dạng mã. Chương trình đầu tiên in ra `time 2.020 s, speed 19.81 m/s` cho một lần thả từ 20 m, từ $T = \sqrt{2h/g} = \qty{2.019620}{s}$ và $v = \sqrt{2gh} = \qty{19.805706}{m/s}$. Nó giữ mọi chữ số và chỉ làm tròn khi in. Một lỗi biên dịch như trộn `int` với `float64` là một lỗi được tìm ra miễn phí.
- Một hàm gói một phép tính dưới một cái tên, với các đối số và kết quả có kiểu và một lời chú thích bắt đầu bằng tên của nó. Phương pháp Euler tính chuyển động rơi theo từng bước thời gian $\Delta t$: $y_{n+1} = y_n + v_n\,\Delta t$ và $v_{n+1} = v_n - g\,\Delta t$, với vận tốc cũ làm quả bóng dịch chuyển. Phép gán nhiều biến của Go tính mọi vế phải trước khi lưu. Độ cao của các bước nằm trên parabol chính xác bị dời muộn đi $\Delta t/2$ và nâng lên $g\,\Delta t^2/8$, nên quả bóng tính theo bước chạm đất muộn khoảng nửa bước: 2,069716 s so với 2,019620 s khi $\Delta t = 0{,}1$ s. Một slice giữ cả quỹ đạo, 22 trạng thái trong trường hợp đó. Một kiểu định nghĩa cho một đơn vị tên riêng của nó, và trình biên dịch từ chối cộng `NewtonSecond` với `PoundForceSecond`. Hệ số 4,4482216152605 là chính xác.
- Một module là một thư mục có `go.mod`. Mỗi thư mục bên dưới là một gói, và các tên bắt đầu bằng chữ hoa được xuất ra. Go trả lỗi về dưới dạng giá trị, được kiểm tra bằng `if err != nil` ngay chỗ gọi hàm. Lệnh `fallcsv` đọc các cờ, ghi quỹ đạo rơi dưới dạng CSV với đơn vị ở dòng tiêu đề, và dừng bằng `log.Fatal` khi bước sai. Việc tính toán và việc vẽ được giữ trong các chương trình riêng, nên tệp là bản ghi những gì mô hình đã cho.
- Một kiểm thử đơn vị kiểm tra một hàm với một đáp số biết được từ bên ngoài mã, với một dung sai và không bao giờ so bằng. Dung sai của một phép kiểm thử một phương pháp số đến từ sai số của phương pháp. Với chuyển động rơi Euler từ trạng thái nghỉ trong một trường đều, sai số của thời điểm chạm đất nằm giữa $\Delta t/2$ và $\Delta t/2 + \Delta t^2/(8T)$ với mọi độ cao và mọi bước. Dung sai $10^{-9}$ s làm mã đúng thất bại. Dung sai $\Delta t$ cho qua một trường sai và một thứ tự cập nhật sai. Cửa sổ làm cả ba lỗi của @ex:gop-tolerance thất bại. Một phép kiểm thử theo bảng chạy một phép kiểm tra trên nhiều trường hợp. Một kiểm thử hội tụ chia đôi bước và kiểm tra rằng sai số giảm $2^p$ lần; với phương pháp Euler $p = 1$, và sáu tỉ số cho lần thả từ 20 m nằm từ 1,996 đến 2,007. Nó không cần đáp số chính xác khi so các lần chạy với nhau, và nó kiểm tra bậc, không kiểm tra phương pháp. Một phép kiểm thử qua được chỉ cho thấy các trường hợp đã kiểm thử là đúng.
- Một phép kiểm thử thất bại cho biết có gì đó sai; thông báo của nó cho biết nên tìm ở đâu. Phiên bản C của `Land`, cập nhật vận tốc trước, thất bại ở `TestNumbers` và `TestBound` và qua được `TestOrder`. Sai số của nó đúng độ lớn nhưng sai dấu. Một dòng in các trạng thái đầu cho thấy nó dời quả bóng ngay ở bước đầu tiên, điều mà @eq:gop-euler-path không cho phép. Một trình gỡ lỗi như `dlv` dừng chương trình tại một dòng và cho xem các biến của nó. Một phép kiểm thử hồi quy, ở đây là `TestLateLanding`, giữ trong bộ kiểm thử trường hợp đã làm lộ một lỗi. `go vet` tìm ra mã biên dịch được nhưng gần như chắc chắn sai, như `%d` cho một `float64`. Một phép đo hiệu năng đo thời gian của mã. Lần nhanh nhất trong ba lần chạy cho 4,66 ns với một lần lặp của vòng lặp trong `Land`. Các lần chạy trên một máy dùng chung khác nhau tới 1,8 lần. Khi đó sai số 1 µs cho lần thả từ 20 m tốn 1 009 811 lần lặp và 4,70 ms.
- Git giữ mọi phiên bản của mã. Một commit là một ảnh chụp kèm lời nhắn và mã băm, và `git diff` cho thấy các dòng đã đổi. Một nhánh giữ một lần thử tách khỏi dãy chính. `git bisect` tìm commit đã làm hỏng một phép kiểm thử bằng cách chia đôi các commit còn nghi ngờ. Nó cần $\lceil \log_2 N \rceil$ lần chạy cho $N$ commit còn nghi ngờ: 7 lần với 99 commit, so với tới 98 lần khi thử từng commit một. Nó dùng được nếu lỗi vào một lần rồi ở lại, phép kiểm thử cho cùng kết luận mỗi lần, và mọi commit đều biên dịch được. Một lần chạy lặp lại được khi kết quả của nó ghi lại commit, phiên bản Go, dữ liệu vào và hạt giống của các số ngẫu nhiên nếu có.
- Gia tốc kế của một điện thoại rơi tự do đọc gần bằng không. Trong bài thực hành, hàm `Interval`, được kiểm thử trước trên các số đọc tự tạo, tìm dãy dài nhất dưới 3 m/s². Năm lần thả mô phỏng từ 0,800 m ở 400 Hz cho các khoảng gồm những mẫu nguyên 2,5 ms, với trung bình 0,405000 s và $s = \qty{1.77}{ms}$. Chuyển động rơi chính xác mất 0,403924 s với $u(T) = \qty{0.76}{ms}$ suy từ vạch. Hiệu 1,08 ms bằng 0,98 lần độ bất định 1,09 ms của nó. Sự tăng của số đọc trên đệm làm điểm cuối trễ 1,06 ms; lực cản không khí và sự quay sẽ cộng thêm vào một lần rơi thật.
- Năm ý tưởng sai gặp bằng chứng của chúng. Một chương trình chạy được vẫn có thể sai, và một bước nhỏ hơn tốn thời gian và gặp một mức sàn. Một phép kiểm thử qua được chỉ bao các trường hợp của nó, 0,1 không chính xác trong một `float64`, và đơn vị thuộc về chương trình và tệp.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $h$ | độ cao thả rơi | @sec:gop-first-program |
| $g$ | gia tốc rơi tự do | @sec:gop-first-program |
| $T$ | thời gian rơi chính xác | @sec:gop-first-program |
| $v$ | tốc độ khi chạm đất | @sec:gop-first-program |
| $\Delta t$ | bước thời gian | @sec:gop-types-functions |
| $t_n$ | thời điểm sau $n$ bước | @sec:gop-types-functions |
| $y_n$ | độ cao sau $n$ bước | @sec:gop-types-functions |
| $v_n$ | vận tốc sau $n$ bước | @sec:gop-types-functions |
| $t_\mathrm{L}$ | thời điểm các bước chạm đất | @sec:gop-tests |
| $e$ | sai số của thời điểm chạm đất, $t_\mathrm{L} - T$ | @sec:gop-tests |
| $p$ | bậc của một phương pháp | @sec:gop-tests |
| $C$ | hệ số của sai số đầu, $e \approx C\,\Delta t^p$ | @sec:gop-tests |
| $N$ | số commit còn nghi ngờ | @sec:gop-version-control |
| $k$ | số lần chạy của một phép chia đôi | @sec:gop-version-control |
| $\bar{t}$ | trung bình của các khoảng rơi tự do | @sec:gop-drop-lab |
| $s$ | độ lệch chuẩn của các khoảng | @sec:gop-drop-lab |
