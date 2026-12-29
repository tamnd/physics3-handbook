---
title: Nhiều electron
source: content/Q2-quantum-mechanics/10-identical-particles/06-idp-screening.md
source_hash: "686f867d"
translator: agent
reviewed_by: ""
---

Trạng thái của 26 electron trong nguyên tử sắt là một hàm của 26 vị trí, và mỗi vị trí có ba toạ độ. Giả sử bạn muốn viết nó ra thành một cái bảng, với chỉ mười giá trị cho mỗi toạ độ. Bạn cần $10^{78}$ con số. Dùng hết mọi nguyên tử của Trái Đất cũng còn xa mới đủ chỗ ghi chúng. Vậy là không ai có hàm đầy đủ của sắt. Thế thì làm sao ta vẫn nói được nhiều điều như vậy về các electron của nó?

## Trường của những electron khác

Lối ra là một mẹo cũ của các nhà thiên văn. Trái Đất cảm thấy Mặt Trời và mọi hành tinh khác. Ở gần đúng bậc một, bạn có thể rải đều mỗi hành tinh trên quỹ đạo của nó. Với electron, việc rải đều còn hợp hơn, vì chúng vốn đã là những đám mây. Hãy lấy một electron. Nó cảm thấy hạt nhân và đám mây trung bình của tất cả các electron khác. Đó gọi là trường trung bình. Trong trường ấy, electron có một hàm sóng riêng, với các mức riêng, như trong hiđrô.

Kế hoạch này có một vòng luẩn quẩn. Muốn tìm trường, bạn cần các đám mây. Muốn tìm các đám mây, bạn cần trường. Ta giải cái vòng ấy bằng cách đi quanh nó. Hãy đoán một trường, tìm các trạng thái trong đó, và lấp chúng từ dưới lên, mỗi hàm hai electron. Rồi tìm trường mới của các đám mây ấy và làm lại từ đầu. Sau chừng mười vòng thì không còn gì thay đổi nữa. Douglas Hartree đã làm điều này năm 1928, với bút chì và một máy tính tay [@hartree1928].

Một đám mây tròn thì dễ tính. Một electron ở khoảng cách $r$ chỉ cảm thấy phần điện tích nằm gần hạt nhân hơn chính nó. Điều này suy ra từ định luật Gauss (@law:gau-gauss). Vậy electron thấy hạt nhân với một phần điện tích bị che đi. Đó gọi là sự chắn. Hãy viết thế năng của nó là $-Z(r)\,e^2/4\pi\varepsilon_0r$. Khi ấy $Z(r)$ là điện tích mà nó cảm thấy, và @fig:idp-screened (a) cho thấy đại lượng này với một electron của natri. Sát hạt nhân, nó gần bằng 11, tức là toàn bộ. Tại $r = a_0$ chỉ còn 2,2. Ngoài $2a_0$, nó gần như đúng bằng 1: mười electron che mười trong số mười một proton.

::: figure fig:idp-screened {fig=q2-10-screened width=1}
Natri trong trường trung bình của chính nó, tính với một phép hiệu chỉnh cho tác dụng của electron lên chính mình [@latter1955]. (a) Điện tích mà một electron cảm thấy ở khoảng cách $r$, theo đơn vị $e$. (b) Mật độ xác suất của khoảng cách, cho electron cuối cùng ở 3s và ở 3p. Dải tô xám là như nhau trong cả hai hình.
:::

## Vì sao s nằm thấp hơn p

Trong hiđrô, các mức 2s và 2p có cùng năng lượng. Đó là một sự tình cờ của thế thuần tuý $1/r$ (@sec:hyd-counting). Trong một trường bị chắn, sự tình cờ ấy không còn.

Hãy so sánh hai trạng thái của electron cuối cùng của liti. Phần lõi có hai electron ở 1s. Một electron ở 2s có một bướu nhỏ bên trong. Theo tính toán, bạn thấy nó gần hạt nhân hơn $a_0$ trong hơn 1 trên 100 lần đo một chút. Sát hạt nhân, nó cảm thấy gần như toàn bộ điện tích 3. Một electron ở 2p bị mômen động lượng của nó giữ ở ngoài. Bạn thấy nó gần hơn $a_0$ chỉ thường xuyên bằng khoảng một nửa. Trong phạm vi nửa $a_0$, tỉ số ấy là hơn hai mươi trên một. Vậy 2s được hút nhiều hơn. Các mức đo được là $\qty{-5.39}{eV}$ cho 2s và $\qty{-3.54}{eV}$ cho 2p. Trong hiđrô, cả hai nằm ở $\qty{-3.40}{eV}$.

Quy tắc này đúng trong mọi nguyên tử có hơn một electron: với cùng $n$, mức nào có $l$ nhỏ hơn thì thấp hơn. Thứ tự là s, p, d, f.

Tính chung lại, electron cuối cùng thấy được bao nhiêu phần của hạt nhân? Một con số cho biết điều đó. Hãy làm như thể electron ở trạng thái $n$ của một nguyên tử có một electron và điện tích $Z_\mathrm{eff}$. Chọn $Z_\mathrm{eff}$ sao cho năng lượng đúng:
$$ E = -\frac{Z_\mathrm{eff}^2\,E_\mathrm{R}}{n^2} . $$ {#eq:idp-zeff}
Đó là **điện tích hạt nhân hiệu dụng**. Nếu phần lõi che hạt nhân một cách hoàn hảo, nó sẽ bằng 1 với electron cuối cùng của một nguyên tử trung hoà.

::: example ex:idp-lithium (Electron cuối cùng của liti)
Năng lượng ion hoá của liti là $\qty{5.392}{eV}$. Hãy tìm $Z_\mathrm{eff}$ cho electron ở 2s. Mức 2p bị giữ với $\qty{3.544}{eV}$. Hãy tìm cả $Z_\mathrm{eff}$ của nó.

*2s.* Giải @eq:idp-zeff theo điện tích: $Z_\mathrm{eff} = n\sqrt{|E|/E_\mathrm{R}} = 2\sqrt{5{,}392/13{,}606} = 1{,}26$.

*2p.* $2\sqrt{3{,}544/13{,}606} = 1{,}02$.

*Đọc kết quả.* Hạt nhân có điện tích 3, và electron ở 2p thấy gần đúng bằng 1. Với nó, phần lõi giống như một điểm. Electron ở 2s thấy thêm một phần tư điện tích, nhờ những lần ghé vào bên trong.
:::

Con số này là một cách tóm gọn. Nó không nói rằng lúc nào electron cũng cảm thấy điện tích 1,26. Nó là một kiểu trung bình trên mọi vị trí mà electron có thể ở, và ở đó electron cảm thấy từ gần 3 xuống đến 1. Độ hụt lượng tử của @eq:hyd-defect nói cùng một điều bằng ngôn ngữ khác. Ở đó $n$ được làm nhỏ đi, ở đây $Z$ được làm lớn lên.

## Thứ tự lấp đầy

Bây giờ hãy dựng các nguyên tử, lần lượt từng nguyên tử một. Mỗi nguyên tử mới có thêm một proton và một electron, và electron ấy vào trạng thái thấp nhất còn trống. Danh sách các trạng thái đã lấp là **cấu hình electron**. Một số nhỏ ở phía trên cho biết số electron của mỗi loại. Liti là $1\mathrm{s}^2\,2\mathrm{s}$ và neon là $1\mathrm{s}^2\,2\mathrm{s}^2\,2\mathrm{p}^6$. Một mức $l$ có $2l + 1$ hàm, mỗi hàm có chỗ cho hai electron. Vậy s nhận 2, p nhận 6, d nhận 10 và f nhận 14.

Chúng được lấp theo thứ tự nào? Bạn chờ đợi lớp thứ hai đến sau lớp thứ nhất và lớp thứ tư đến sau lớp thứ ba. Điều này đúng cho đến agon, nơi 3p đã đầy. Rồi một bất ngờ đến. Electron tiếp theo, trong kali, không vào 3d. Nó vào 4s.

@fig:idp-order cho biết vì sao. Trong trường của phần lõi kali, trạng thái 3d bị quả đồi của mômen động lượng giữ ở ngoài. Nó thấy một điện tích và nằm ở $\qty{-1.7}{eV}$, gần như trong hiđrô. Trạng thái 4s ở xa hơn tính theo trung bình, nhưng nó lặn vào trong và nằm ở $\qty{-4.3}{eV}$. Vậy 4s thắng. Các con số này là số đo: đó là các mức của nguyên tử kali.

::: figure fig:idp-order {fig=q2-10-order width=1}
Các mức của những electron ngoài theo số hiệu nguyên tử, tính trong trường trung bình. Thang chia là logarit. Cho đến kali, 3d nằm cao và không dịch chuyển, vì nó chỉ thấy một điện tích. Rồi nó rơi xuống, và ở canxi nó nằm dưới 4s.
:::

Nhưng hãy xem điều gì xảy ra sau đó. Cứ thêm một proton, quả đồi trước 3d lại bớt quan trọng, và đột nhiên trạng thái này lọt vào trong. Ở đó nó cảm thấy một điện tích lớn và rơi rất dốc. Trong phép tính, nó vượt qua 4s ngay ở canxi. Trong tự nhiên, canxi vẫn lấy 4s, và scandi là nguyên tố đầu tiên có một electron ở 3d. Sau đó, mười nguyên tố liên tiếp lấp 3d. Vậy câu "4s nằm dưới 3d" đúng với kali và với canxi, và không đúng với sắt.

Một quy tắc đơn giản mô tả gần như toàn bộ thứ tự: mức nào có tổng $n + l$ nhỏ hơn thì đến trước, và khi các tổng bằng nhau thì mức có $n$ nhỏ hơn đến trước, @fig:idp-filling. Nó cho
$$ 1\mathrm{s},\ 2\mathrm{s},\ 2\mathrm{p},\ 3\mathrm{s},\ 3\mathrm{p},\ 4\mathrm{s},\ 3\mathrm{d},\ 4\mathrm{p},\ 5\mathrm{s},\ 4\mathrm{d},\ 5\mathrm{p},\ 6\mathrm{s},\ 4\mathrm{f},\ 5\mathrm{d},\ 6\mathrm{p},\ 7\mathrm{s},\ 5\mathrm{f},\ 6\mathrm{d} . $$ {#eq:idp-filling}

::: figure fig:idp-filling {fig=q2-10-filling width=0.8 interactive=idp-fill}
Quy tắc cho thứ tự lấp đầy. Mỗi ô là một mức, kèm số chỗ dành cho electron. Hãy đi theo các mũi tên từ trên xuống, lần lượt từng mũi tên. Trong hình động, bạn thêm từng electron một, và bạn có thể cho chúng một spin khác.
:::

Quy tắc này không phải là một định luật. Trong 108 nguyên tố đầu tiên, 20 nguyên tố có trạng thái cơ bản khác. Crom có $3\mathrm{d}^5\,4\mathrm{s}$ thay vì $3\mathrm{d}^4\,4\mathrm{s}^2$, và đồng có $3\mathrm{d}^{10}\,4\mathrm{s}$ thay vì $3\mathrm{d}^9\,4\mathrm{s}^2$. Hai mức nằm gần nhau như thế có thể đổi chỗ chỉ vì lực đẩy được lợi một chút. Khi ấy chỉ một phép đo hoặc một phép tính chính xác mới cho biết thứ tự.

::: example ex:idp-iron (Sắt và ion của nó)
Sắt có 26 electron. (a) Hãy viết cấu hình của nó. (b) Có bao nhiêu electron ở 3d không có bạn cùng đôi với spin ngược lại? (c) Electron nào mất trước, khi sắt trở thành ion Fe²⁺?

*(a)* Đi dọc theo @eq:idp-filling: $1\mathrm{s}^2\,2\mathrm{s}^2\,2\mathrm{p}^6\,3\mathrm{s}^2\,3\mathrm{p}^6$ nhận 18 electron, và đó là agon. $4\mathrm{s}^2$ đưa lên 20. Sáu electron cuối vào 3d. Viết gọn: $[\mathrm{Ar}]\,3\mathrm{d}^6\,4\mathrm{s}^2$.

*(b)* Có năm hàm ở 3d. Các electron lấy những hàm khác nhau chừng nào còn có thể, với spin cùng hướng, vì như thế lực đẩy nhỏ hơn (@sec:idp-helium). Năm electron ngồi được như vậy. Electron thứ sáu phải vào chung với một trong số đó, với spin ngược lại. Vậy bốn electron còn lại không có bạn cùng đôi.

*(c)* Hai electron ở 4s, dù chúng đến trước. Trong sắt, 3d nằm sâu trong nguyên tử, và 4s là lớp ngoài. Ion ấy là $[\mathrm{Ar}]\,3\mathrm{d}^6$.

*Đọc kết quả.* Thứ tự lấp đầy đi từ nguyên tố này sang nguyên tố khác, và mỗi bước cũng thêm một proton. Lấy electron ra khỏi một nguyên tử là một con đường khác. Không gì bảo rằng nó phải là danh sách ấy đọc ngược lại.
:::

Trường trung bình tốt đến đâu? Với electron cuối cùng của natri, phép tính đứng sau @fig:idp-screened cho $\qty{5.14}{eV}$, và giá trị đo được cũng là $\qty{5.14}{eV}$. Với 3p và 3d, nó cho 3,05 và 1,52, so với giá trị đo 3,04 và 1,52. Với agon, nó cho 14,5 thay vì $\qty{15.8}{eV}$. Vậy đó là một hình ảnh tốt, nhưng chưa hoàn hảo. Nó bỏ qua việc các electron tránh nhau trong từng khoảnh khắc. Khi cần chính xác, người ta thêm điều này vào từng bước, và tập C1 cho thấy cách làm.

::: check chk:idp-screening
1. Một electron của nguyên tử agon ($Z = 18$) tình cờ ở xa phía ngoài. Nó cảm thấy điện tích nào? Còn khi ở sát hạt nhân thì sao?
2. Electron cuối cùng của kali ở 4s và bị giữ với $\qty{4.34}{eV}$. Hãy tìm $Z_\mathrm{eff}$.
3. Hãy viết cấu hình của photpho, $Z = 15$. Có bao nhiêu electron của nó không có bạn cùng đôi?
:::
