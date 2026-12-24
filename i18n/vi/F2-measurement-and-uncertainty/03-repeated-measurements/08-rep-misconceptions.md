---
title: Các quan niệm sai
source: content/F2-measurement-and-uncertainty/03-repeated-measurements/08-rep-misconceptions.md
source_hash: "1c47e03d"
translator: agent
reviewed_by: ""
---

Các số đọc lặp lại dễ dẫn tới sáu ý sai, và báo cáo thực hành có đủ cả sáu. Dưới đây, mỗi ý được trả lời bằng các kết quả của chương này.

::: misconception mis:rep-s-falls (Độ lệch chuẩn giảm khi bạn lấy thêm số đọc)
Độ lệch chuẩn thực nghiệm $s(q_k)$ ước lượng độ tản $\sigma$ của các số đọc đơn lẻ, là một tính chất của quá trình: ngón tay cái của bạn, đồng hồ bấm giây, dao động. Thêm số đọc không làm thay đổi quá trình, nên $s$ ổn định gần $\sigma$ thay vì giảm (@sec:rep-standard-deviation, @fig:rep-s-spread). Trong bài thực hành, hai mươi lần bấm giờ một dao động có $s = 0{,}073$ s, gần với 0,079 s của mười lần đầu. Thứ giảm đi là độ lệch chuẩn của giá trị trung bình, $s/\sqrt{n}$.
:::

::: misconception mis:rep-no-limit (Độ bất định của một giá trị trung bình có thể làm nhỏ bao nhiêu tùy ý)
Định luật $s/\sqrt{n}$ chỉ đúng với các số đọc độc lập từ một phân bố, với độ tản lớn so với độ phân giải (@sec:rep-standard-error). Trong thực tế, mỗi điều kiện cho một mức sàn. Một độ phân giải lớn hơn độ tản để lại một sai số mà mọi số đọc cùng chịu. Một độ trôi làm giá trị trung bình đuổi theo một giá trị đang di chuyển. Một tương quan $\rho$ giữa mọi số đọc để lại một phương sai gần $\rho\sigma^2$, dù $n$ lớn đến đâu (@eq:rep-var-mean-rho, @fig:rep-law-fails). Còn một sai số giống nhau trong mọi số đọc, như một ngón tay cái luôn dừng sớm, hoàn toàn không hiện ra trong độ tản.
:::

::: misconception mis:rep-drop-outlier (Một số đọc nằm xa các số khác là một sai lầm và có thể bỏ đi)
Một số đọc nằm xa phần còn lại có thể là một sơ suất, hoặc có thể là một phần thật của độ tản. Chỉ từ con số thì bạn không thể biết là trường hợp nào. Bỏ các số đọc vì chúng nằm xa làm $s$ quá nhỏ và kết quả quá tự tin. Hãy tìm nguyên nhân trước: một lần bấm dừng bị lỡ, một giá trị gõ sai, một thay đổi của dụng cụ. Giá trị thứ ba của Cavendish là một lỗi in, được tìm ra bằng cách kiểm tra phép tính của ông. Sáu giá trị đầu tiên của ông được đo với một sợi dây khác (@sec:rep-cavendish). Nếu bạn tìm ra nguyên nhân, hãy sửa hoặc loại số đọc đó và nói rõ điều đó. Nếu không, hãy giữ nó, và so sánh giá trị trung bình với trung vị (@sec:rep-mean).
:::

::: misconception mis:rep-n-or-n-minus-1 (Chia cho $n$ thay vì $n - 1$ là một chi tiết không bao giờ quan trọng)
Các độ lệch được đo từ giá trị trung bình, mà chính các số đọc đã cố định. Vì vậy tổng bình phương của chúng nhỏ hơn tổng bình phương tính từ tâm thật. Chia cho $n$ làm $s^2$ nhỏ quá, tính trung bình, một hệ số $(n - 1)/n$ (@sec:rep-standard-deviation). Với hai số đọc, đó là một hệ số 2 trong phương sai, và với năm số đọc là 20 phần trăm.
:::

::: misconception mis:rep-se-is-spread (Độ lệch chuẩn của giá trị trung bình là độ tản của các số đọc)
Hai đại lượng trả lời hai câu hỏi khác nhau. Độ lệch chuẩn thực nghiệm $s(q_k)$ cho biết một số đọc mới đơn lẻ có khả năng rơi cách tâm bao xa. Độ lệch chuẩn của giá trị trung bình $s(\bar{q}) = s/\sqrt{n}$ cho biết giá trị trung bình có khả năng cách giá trị mà nó ước lượng bao xa (@sec:rep-standard-error). Với hai mươi lần bấm giờ một dao động trong bài thực hành, $s = 0{,}073$ s và $s(\bar{q}) = 0{,}016$ s (@sec:rep-pendulum-timing-lab). Nhầm lẫn chúng là một sai số theo hệ số $\sqrt{n}$.
:::

::: misconception mis:rep-removes-errors (Các số đọc lặp lại loại bỏ mọi sai số)
Việc lặp lại chỉ lấy trung bình loại bỏ các sai số thay đổi từ số đọc này sang số đọc khác. Một sai số mà mọi số đọc cùng chịu vẫn giữ nguyên trong giá trị trung bình như trong mỗi số đọc (@sec:rep-type-a, @sec:rep-cavendish). Đó có thể là độ lệch không của một dụng cụ, sự đoán trước của ngón tay cái bạn, hay lực hút giữa các bộ phận của cân Cavendish. Một độ bất định loại A chỉ bao gồm những gì đã thay đổi trong khi bạn lặp lại. Các sai số chung cần các thành phần loại B. Phép so sánh với điện thoại trong bài thực hành kiểm tra một trong số chúng (@sec:rep-pendulum-timing-lab).
:::
