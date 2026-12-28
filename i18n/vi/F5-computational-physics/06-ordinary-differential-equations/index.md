---
title: Phương trình vi phân thường
source: content/F5-computational-physics/06-ordinary-differential-equations/index.md
source_hash: "62b180b1"
translator: agent
reviewed_by: ""
---

::: figure fig:ode-opening {fig=f5-06-opening width=1}
Sao chổi 2P/Encke từ năm 2017 đến năm 2027, theo các vị trí của JPL Horizons trong bộ dữ liệu horizons-encke. (a) Quỹ đạo của sao chổi và của các hành tinh tính đến Sao Mộc, nhìn từ phía bắc của mặt phẳng hoàng đạo. Mặt Trời ở tâm. Các chấm đánh dấu vị trí sao chổi sau mỗi 30 ngày trên vòng quỹ đạo cuối cùng. (b) Khoảng cách giữa vị trí tính được của sao chổi và vị trí theo Horizons, theo thời gian, trên thang logarit. Ba mô hình là riêng Mặt Trời, Mặt Trời cùng Sao Mộc và Sao Thổ, và mô hình đầy đủ. Mô hình đầy đủ thêm cả tám hành tinh, lực đẩy của các luồng khí phụt từ sao chổi và một số hạng tương đối tính. Các sai số dưới 1 km không được vẽ. Dải tô cho biết độ bất định của vị trí theo Horizons, từ 100 đến 500 km.
:::

Năm 1705, Edmond Halley công bố quỹ đạo của 24 sao chổi, tính từ những lần quan sát xưa [@halley1705]. Ba trong số đó, xuất hiện vào các năm 1531, 1607 và 1682, có quỹ đạo gần như trùng nhau. Halley kết luận rằng đó là cùng một sao chổi, cứ 75 hay 76 năm lại quay về. Ông chờ nó trở lại vào năm 1758. Khoảng cách giữa các lần trở lại chênh nhau chừng một năm, và Halley cho rằng đó là do lực hút của Sao Mộc.

Năm 1757, Alexis Clairaut bắt tay tính lực hút ấy. Cùng với Joseph Lalande và Nicole-Reine Lepaute, ông theo dõi sao chổi và hai hành tinh lớn nhất là Sao Mộc và Sao Thổ trong suốt 150 năm [@grier2005]. Ba người tính bằng tay trong nhiều tháng. Tháng 11 năm 1758, Clairaut công bố rằng sao chổi sẽ đi qua điểm gần Mặt Trời nhất vào giữa tháng 4 năm 1759, sai lệch trong vòng một tháng. Nó đi qua vào ngày 13 tháng 3 năm 1759, nằm trong khoảng một tháng ấy. Sao Mộc và Sao Thổ đã níu nó chậm lại khoảng 618 ngày.

Nhiều tháng tính tay của ba người nay chỉ còn là một vòng lặp vài dòng. Chương này viết vòng lặp đó. Các định luật Newton cho gia tốc của mỗi vật từ vị trí của tất cả các vật. Máy tính đẩy vị trí và vận tốc tiến dần theo thời gian, mỗi lần một bước ngắn.

Sao chổi của chương là 2P/Encke, cũng là sao chổi của Chương 3. Nó quay quanh Mặt Trời 3,30 năm một vòng, nên mười năm ứng với ba vòng quỹ đạo. Chương 3 đặt nó trên một elip cố định nhờ phương trình Kepler (@sec:rts-newton). Elip ấy bỏ qua các hành tinh. Nó cũng bỏ qua một lực đẩy mà Johann Encke phát hiện năm 1819: mỗi lần trở lại, sao chổi đến sớm hơn vài giờ so với mức mà lực hấp dẫn cho phép. Năm 1950, Fred Whipple giải thích phần sớm ấy bằng các luồng khí phụt ra từ một nhân băng [@whipple1950].

Vậy chương này đặt câu hỏi: liệu vài dòng mã có theo được một sao chổi trong mười năm? Phép thử là lịch thiên văn của JPL Horizons, tức các vị trí mà NASA dùng để hướng kính thiên văn và tàu vũ trụ của mình [@horizons2026]. Bộ dữ liệu `horizons-encke` chứa vị trí của sao chổi, Mặt Trời và các hành tinh sau mỗi 10 ngày, từ năm 2017 đến năm 2027.

@fig:ode-opening (b) cho câu trả lời. Với riêng Mặt Trời, sao chổi tính được lệch 42 triệu km sau mười năm, hơn một phần tư khoảng cách từ Trái Đất đến Mặt Trời. Thêm Sao Mộc và Sao Thổ, sai số giảm xuống còn 1,4 triệu km. Với cả tám hành tinh, các luồng khí phụt và một số hạng nhỏ của thuyết tương đối, chương trình bám sát Horizons trong phạm vi 114 km. Bản thân vị trí của sao chổi cũng có độ bất định từ 100 đến 500 km.

Chương này xây dựng chương trình theo từng bước. @sec:ode-first-order viết mọi phương trình chuyển động thành một hệ cấp một, và nhắc lại phương pháp Euler. @sec:ode-runge-kutta xây dựng phương pháp điểm giữa và phương pháp Runge-Kutta bậc 4, thường gọi là RK4. @sec:ode-adaptive cho bước thu ngắn lại gần Mặt Trời và giãn dài khi ở xa. @sec:ode-stiff bàn về phương trình cứng, nơi độ ổn định chứ không phải độ chính xác giới hạn bước, và dùng bước Euler ẩn cho chúng. @sec:ode-comet lần lượt thêm các hành tinh, khí phụt và tương đối tính vào lực tác dụng lên sao chổi. Trong bài thực hành ở @sec:ode-encke-lab, bạn chạy chương trình so với dữ liệu, và cân sai số của các bước với sai số của mô hình. @sec:ode-misconceptions khép lại chương với bốn ý nghĩ sai.

## Mục tiêu

Sau chương này, bạn có thể:

- viết một phương trình chuyển động cấp bất kì thành một hệ cấp một, và nói khi nào nghiệm của nó tồn tại và duy nhất;
- tích phân một hệ bằng phương pháp Euler, phương pháp điểm giữa và RK4, và nêu bậc cùng chi phí của mỗi phương pháp;
- đo bậc của một phương pháp từ các sai số ứng với nhiều độ dài bước;
- ước lượng sai số của một bước bằng phép chia đôi bước, và cho bước tự điều chỉnh theo một dung sai;
- phân biệt sai số của một bước với sai số ở cuối một lượt chạy;
- nhận ra một phương trình cứng, và dùng một bước ẩn cho nó;
- theo dõi sao chổi 2P/Encke trong mười năm và so với lịch thiên văn của JPL.

## Bạn đã sẵn sàng chưa?

Chương này dùng phương pháp Euler từ Chương 1 (@sec:gop-types-functions) và từ Tập F3 (@sec:fod-euler). Chương cũng dùng định luật vạn vật hấp dẫn của Newton, các định luật Kepler và chuỗi Taylor của hàm hai biến. Hãy thử trả lời các câu hỏi sau.

::: check chk:ode-ready
1. Viết $y'' = -y$ thành hai phương trình chỉ chứa đạo hàm cấp một.
2. Thực hiện một bước Euler cho $y' = -2y$ từ $y(0) = 1$ với $h = 0{,}1$. So sánh với giá trị đúng $y(0{,}1)$.
3. Khai triển $f(t + h, y + k)$ đến bậc nhất theo $h$ và $k$.
4. Một elip quanh Mặt Trời có bán trục lớn $a = 2{,}2$ au và tâm sai $e = 0{,}85$. Điểm cận nhật của nó cách Mặt Trời bao xa?
:::

## Dự đoán

Trước khi đọc tiếp, hãy ghi lại câu trả lời của bạn. (1) Phương pháp Euler theo sao chổi Encke đi hết một vòng quỹ đạo kể từ điểm cận nhật, với bước một ngày. Sao chổi tính được dừng lại ở đâu: lại gần điểm cận nhật, cách đó vài phần mười au, hay cách Mặt Trời hơn 10 au? (2) Bước của RK4 giảm đi một nửa. Sai số ở cuối giảm đi bao nhiêu lần: 2, 4 hay 16? (3) Một cách chọn bước giữ sai số của mỗi bước ở một mức cố định theo sao chổi Encke đi hết vòng quỹ đạo. Bước dài nhất dài hơn bước ngắn nhất bao nhiêu lần: khoảng 2 lần, 10 lần hay 80 lần? (4) Bismut-214 phân rã với chu kì bán rã 20 phút thành poloni-214, chất có chu kì bán rã 163 micrô giây. Phương pháp Euler cần bao nhiêu bước để theo cặp chất này trong một giờ: khoảng 100, 10 000 hay hàng triệu? @sec:ode-first-order, @sec:ode-runge-kutta, @sec:ode-adaptive và @sec:ode-stiff cho câu trả lời, và @exr:ode-predict-check đề nghị bạn kiểm tra lại câu trả lời của mình.
