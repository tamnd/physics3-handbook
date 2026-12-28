---
title: Nghiệm và cực tiểu
source: content/F5-computational-physics/03-roots-and-minima/index.md
source_hash: "38a54ab6"
translator: agent
reviewed_by: ""
---

::: figure fig:rts-opening {fig=f5-03-opening width=1}
Quỹ đạo của sao chổi 2P/Encke, với bán trục lớn $a = 2{,}2182$ au và tâm sai $e = 0{,}84709$ [@sbdb2026encke]. Mặt Trời nằm ở một tiêu điểm, và đường tròn nét đứt bán kính $a$ có chung tâm với elip. Sao chổi được vẽ vào ngày 1 tháng 1 các năm 2025, 2026 và 2027. Với mỗi ngày, một đường mảnh từ tâm tạo với trục lớn góc dị thường tâm sai $E$. Sao chổi nằm trên elip, ngay dưới hoặc ngay trên điểm mà đường đó cắt đường tròn. Dị thường trung bình $M$ tăng đều theo thời gian, nhưng $E$, và cùng với nó là sao chổi, lao rất nhanh quanh đầu elip gần Mặt Trời.
:::

Sao chổi 2P/Encke quay quanh Mặt Trời mỗi 3,30 năm, một trong những chu kì ngắn nhất của các sao chổi. Quỹ đạo của nó là một elip dẹt. Ở điểm cận nhật nó đi qua cách Mặt Trời 0,339 au, ở phía trong quỹ đạo của Sao Thủy. Ở điểm viễn nhật nó ra xa tới 4,10 au, ở giữa quỹ đạo Sao Hỏa và quỹ đạo Sao Mộc, gần quỹ đạo Sao Mộc hơn. Giả sử bạn muốn hướng kính thiên văn về nó vào ngày 1 tháng 1 năm 2027. Quỹ đạo đã được biết tới nhiều chữ số [@sbdb2026encke]. Thời điểm của lần cận nhật gần nhất cũng đã biết. Câu hỏi là tại một thời điểm cho trước, sao chổi ở đâu trên elip.

Kepler đã trả lời câu hỏi đó vào năm 1609, qua hai bước. Bước thứ nhất dễ. *Dị thường trung bình* $M = 2\pi(t - t_\mathrm{p})/P$ tăng đều theo thời gian $t$ kể từ lúc cận nhật, trong đó $t_\mathrm{p}$ là thời điểm cận nhật và $P$ là chu kì. Bước thứ hai khó. Vị trí suy ra từ *dị thường tâm sai* $E$, góc trong @fig:rts-opening, và $E$ thỏa mãn phương trình Kepler,

$$ M = E - e\sin E. $$ {#eq:rts-kepler}

Biết $E$, công thức cho ngay $M$. Biết $M$, không có công thức nào gồm một số hữu hạn các hàm quen thuộc cho ra $E$. Sao chổi Encke có $e = 0{,}847$, nên số hạng $e\sin E$ không hề nhỏ, và một chuỗi ngắn theo $e$ cũng không dùng được. Ngày 1 tháng 1 năm 2027, dị thường trung bình của Encke là $347{,}98°$. Khi đó sao chổi còn 40 ngày nữa mới tới điểm cận nhật kế tiếp, và nó đang chuyển động nhanh. Chính Kepler đã giải những phương trình như thế bằng cách đoán rồi sửa.

Chương này biến việc đoán rồi sửa thành các phương pháp. Bạn bắt đầu với một phương trình $f(x) = 0$ và một cách tính $f$. Một phương pháp tạo ra một dãy giá trị đoán, kết thúc ở gần một nghiệm. Hai câu hỏi quyết định nên dùng phương pháp nào. Nó chắc chắn tới được nghiệm đến mức nào? Nó cần bao nhiêu lần tính $f$ để đạt một độ chính xác cho trước? Phương pháp chia đôi chắc chắn nhưng chậm. Phương pháp Newton nhanh khi ở gần nghiệm và có thể thất bại khi ở xa. Phương pháp dây cung gần nhanh bằng Newton mà không cần đạo hàm. Một cách phối hợp an toàn giữa nó và phương pháp chia đôi cho ra phương pháp được dùng trong thực tế. Nửa sau của chương tìm cực tiểu, giải các phương trình của vật lí, và đo góc của một vật nặng treo trong một bài thực hành.

## Mục tiêu

Học xong chương này, bạn có thể:

- giải $f(x) = 0$ bằng phương pháp chia đôi, phương pháp Newton, phương pháp dây cung và một cách phối hợp an toàn giữa bước chia đôi và bước dây cung;
- phát biểu các điều kiện để mỗi phương pháp hội tụ;
- cho biết bậc của mỗi phương pháp, tìm số bước nó cần với một dung sai cho trước, và so sánh chi phí của chúng theo số lần tính $f$;
- chọn một dung sai mà phép tính số có thể đạt tới, và dừng một phương pháp bằng một quy tắc không thể lặp mãi;
- nhận ra những chỗ phương pháp Newton thất bại: tiếp tuyến nằm ngang, một chu trình, và điểm xuất phát quá xa;
- giải phương trình Kepler để tìm dị thường tâm sai của một sao chổi tại một ngày cho trước;
- tìm cực tiểu bằng phương pháp lát cắt vàng và bằng phương pháp Newton áp dụng cho $f'$;
- đưa một bài toán vật lí về việc tìm nghiệm, và giải nó bằng phương pháp thích hợp.

## Bạn đã sẵn sàng chưa?

Chương này dùng khoảng cách giữa các số dấu phẩy động và epsilon máy (@sec:flt-floats), đạo hàm và tiếp tuyến, và chuỗi Taylor tới cấp hai. Hãy thử trả lời các câu hỏi sau.

::: check chk:rts-ready
1. Khoảng cách giữa các số `float64` gần 0,84 là bao nhiêu? Hãy dùng $\epsilon_\mathrm{m} = 2^{-52}$ và quy tắc của @sec:flt-floats.
2. Viết phương trình tiếp tuyến của $f(x) = x^2 - 2$ tại $x = 1$, và tìm chỗ nó cắt trục $x$.
3. Viết chuỗi Taylor của $\sin E$ quanh $E = 0$ tới số hạng chứa $E^3$.
4. Phải chia đôi 1 bao nhiêu lần để được một số nhỏ hơn $10^{-12}$?
:::

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. (1) Một phương pháp, ở mỗi bước, chia đôi một khoảng có chứa nghiệm. Bắt đầu từ một khoảng dài $\pi$, nó cần bao nhiêu bước để khoanh nghiệm tới $10^{-12}$: khoảng 10, 40 hay 1000? (2) Một phương pháp, ở mỗi bước, nhân đôi số chữ số đúng. Bắt đầu với một chữ số đúng, nó cần bao nhiêu bước để có 15 chữ số? (3) Một phương pháp bước tới chỗ tiếp tuyến cắt trục hoành có thể nhảy qua lại mãi giữa hai điểm không? @sec:rts-bisection và @sec:rts-newton cho câu trả lời, và @exr:rts-predict-check yêu cầu bạn kiểm tra câu trả lời của mình.
