---
title: Ghi chú
source: content/Q2-quantum-mechanics/04-the-harmonic-oscillator/notes.md
source_hash: "121b6381"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Các bậc bằng nhau có trước cả cơ học lượng tử. Năm 1900, Max Planck muốn giải thích màu của ánh sáng phát ra từ một lò nung. Ông chỉ cho các dao động tử nhỏ trong thành lò nhận năng lượng theo từng phần [@planck1900b]. Ông không biết vì sao lại như thế. Các mức của ông là $n\hbar\omega$, không có một nửa.
:::

Cái một nửa ấy đến từ các phân tử. Năm 1925, Robert Mulliken so sánh các dải phổ của bo monoxit ứng với hai đồng vị của bo [@mulliken1925]. Phân tử nặng hơn có các bậc nhỏ hơn, và các vạch của hai phân tử lệch nhau. Các độ lệch chỉ khớp nếu đếm các mức là $\frac12, \frac32, \frac52$ chứ không phải 0, 1, 2. Vậy là năng lượng điểm không đã nằm trong số liệu vài tháng trước khi có một lí thuyết cho nó.

Cũng trong năm ấy, Werner Heisenberg viết bài báo đầu tiên của cơ học lượng tử [@heisenberg1925]. Dao động tử là bài thử của ông, và ông tìm ra các mức có một nửa. Vài tháng sau, Erwin Schrödinger giải nguyên tử hiđrô bằng phương trình sóng của mình. Dao động tử có mặt trong bài báo thứ hai của ông, cùng với các đa thức mà bạn đã gặp ở @sec:qho-series [@schrodinger1926b]. Charles Hermite đã nghiên cứu chúng từ năm 1864, mà không hề nghĩ đến nguyên tử.

Cũng trong mùa hè năm 1926, Schrödinger viết một bài báo ngắn cho đông đảo bạn đọc [@schrodinger1926c]. Ông muốn cho thấy sóng có thể cư xử như hạt, và ông dựng nên bó sóng biết dao động mà vẫn giữ nguyên hình dạng. Ông hi vọng mọi sóng đều làm được như vậy. Hendrik Lorentz đã viết thư cho ông rằng chúng không làm được, và Lorentz đúng. Lò xo là một ngoại lệ.

Suốt một thời gian dài, bó sóng ấy chỉ là một ví dụ đẹp. Năm 1963, Roy Glauber dùng những trạng thái như thế để mô tả ánh sáng của laser, và ông đặt cho chúng cái tên trạng thái kết hợp [@glauber1963]. Chiếc laser đầu tiên đã ra đời trước đó vài năm. Năm 2005, ông nhận giải Nobel cho công trình này. Philip Morse 25 tuổi khi ông tìm ra cái giếng của mình cho các phân tử, năm 1929 [@morse1929]. Đến nay, đó vẫn là mô hình đầu tiên mà người ta đem ra thử.

Hiđrô nặng do Harold Urey và các cộng sự tìm ra vào cuối năm 1931 [@urey1932]. Họ đã làm giàu nó bằng cách để hiđrô lỏng sôi cạn dần. Các phân tử nhẹ rời khỏi chất lỏng dễ hơn một chút, và lí do chính là năng lượng điểm không.

## Ứng dụng ngày nay

Cacbon monoxit là khí độc mà lại không có mùi. Có những thiết bị theo dõi không khí của thành phố hoặc khí thải của ô tô. Chúng chiếu ánh sáng hồng ngoại $\qty{4.67}{\micro m}$ qua khí và đo xem mất đi bao nhiêu. Các vệ tinh tìm đúng dải ấy từ trên cao. Chúng thấy khói của những trận cháy rừng lớn trôi quanh Trái Đất.

Các bác sĩ dùng độ lệch giữa các đồng vị. Người bệnh nuốt một lượng nhỏ một chất có cacbon 13. Nếu trong dạ dày có một loại vi khuẩn nhất định, nó phân giải chất ấy, và hơi thở sau đó chứa nhiều cacbon đioxit có cacbon 13 hơn. Dải hồng ngoại của khí này bị lệch đi, nên một thiết bị có thể đếm được nó.

Các ion đơn lẻ trong bẫy là những lò xo sạch nhất hiện có. Ánh sáng laser làm lạnh chúng đến trạng thái thấp nhất rồi nâng chúng lên từng bậc một. Một số đồng hồ tốt nhất và một số máy tính lượng tử hoạt động với những ion như thế.

Các gương trong máy dò sóng hấp dẫn treo trên những sợi dây, và mỗi gương có khối lượng 40 kilôgam. Một máy dò theo dõi bốn gương của nó bằng ánh sáng laser, và đẩy ngược lại mỗi chuyển động. Năm 2021, nó giữ cho dao động chung của các gương yên đến mức chỉ còn khoảng 11 bậc [@whittle2021]. Ở trạng thái thấp nhất, $\Delta x$ sẽ vào khoảng $\qty{8e-20}{m}$.

## Sách khác

Ở chương hai, Griffiths và Schroeter giải bài toán dao động tử hai lần, trước hết bằng chiếc thang, rồi bằng chuỗi [@griffiths2018]. Shankar dành riêng cho nó một chương, và giải thích cẩn thận vì sao dao động tử có mặt ở khắp nơi [@shankar1994]. Landau và Lifshitz chỉ cần vài trang cho nó [@landau1977]. Hãy đọc hai ông khi bạn đã biết kết quả.

## Thảo luận

- Hai nguyên tử của một phân tử lạnh có năng lượng, mà không ai lấy nó ra được. Nó có còn là năng lượng không?
- Một nghiệm chạy đi mất vẫn thoả mãn phương trình như mọi nghiệm khác. Ai quyết định rằng nó không phải là một trạng thái?
- Bạn tìm thấy một hạt ở ngoài điểm quay lui của nó. Định luật bảo toàn năng lượng có bị vi phạm không? Phép đo của bạn đã làm gì?
- Quả bóng dao động, còn các trạng thái thì không. Khi bạn cộng những thứ đứng yên, chuyển động từ đâu mà ra?
- Một hạt có năng lượng xác định, và không có gì ở nó thay đổi. Bạn có gọi đó là chuyển động không?
- Trạng thái kết hợp là thứ gần với quả bóng nhất. Còn điều gì khác nhau?
- Một chiếc đồng hồ cũ và một phân tử đều là lò xo. Con lắc của đồng hồ có một số $n$ theo nghĩa nào?
- Không khí trong suốt với ánh sáng hồng ngoại vì các nguyên tử của nó đi thành cặp giống nhau. Nếu không phải thế, Trái Đất sẽ ra sao?

## Đi tiếp đến đâu

Parabol sẽ theo bạn suốt cả vật lí. Một tinh thể là một số rất lớn các lò xo, và các bậc của chúng giải thích cách nó trữ nhiệt (T1). Bản thân ánh sáng là một tập hợp các dao động tử. Các bậc của chúng là photon, và hai toán tử bậc thang sinh ra photon rồi lấy chúng đi. Chương 5 trao cho các toán tử đầy đủ quy tắc của chúng, còn Chương 6 xét hiệu của hai thứ tự, gốc rễ của mọi độ bất định. Chương 7 để cho phân tử quay, và khi đó nhiều vạch trong @fig:qho-opening mới có ý nghĩa của chúng. Chương 11 xét phần mà parabol bỏ sót.
