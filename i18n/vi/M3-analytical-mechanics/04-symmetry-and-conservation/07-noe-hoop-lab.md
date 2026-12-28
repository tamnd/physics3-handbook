---
title: "Thực hành: hạt cườm trên vòng quay"
source: content/M3-analytical-mechanics/04-symmetry-and-conservation/07-noe-hoop-lab.md
source_hash: "48689ee2"
translator: agent:m1ch12
reviewed_by: ""
---

@sec:noe-energy đã thấy rằng hạt cườm trên vòng quay giữ hàm năng lượng $h$ trong khi năng lượng của nó thay đổi. Những vị trí mà nó có thể nằm yên suy ra từ cùng hàm Lagrange đó. Trên tốc độ góc $\Omega_\mathrm{c} = \sqrt{g/R}$, đáy vòng thôi là chỗ trũng, và hạt cườm dịch ra đến $\cos\theta_\mathrm{b} = g/(R\Omega^2)$, như @sec:lag-turning-hoop đã tìm ra. Bài thực hành này kiểm tra chỗ rẽ nhánh đó bằng một cái móc áo, một máy khoan và một điện thoại.

::: figure fig:noe-lab-setup {fig=m3-04-lab-setup width=1}
Bố trí thí nghiệm, không theo tỉ lệ. (a) Như điện thoại thấy. Máy khoan kẹp chuôi của một vòng dây thép đặt trong hộp trong suốt, và một hạt cườm nằm trên dây. (b) Nhìn từ trên: điện thoại quay phim từ khoảng cách $D$, ngang tầm tâm vòng. Hạt cườm chỉ nằm trong mặt phẳng vuông góc với hướng nhìn của máy ảnh khi vòng quay mặt về phía máy.
:::

## Điện thoại thấy gì

Vòng quay, nên máy ảnh thấy nó chính diện hai lần mỗi vòng và thấy nó nằm cạnh hai lần. Độ cao của hạt cườm không phụ thuộc vào góc quay. Khoảng cách của nó đến trục, nhìn từ bên cạnh, dao động giữa $R\sin\theta$ và không. Vậy hãy đọc độ cao, không đọc khoảng cách ngang, và đọc nó trong một khung hình mà vòng quay mặt về phía máy ảnh.

Khung hình quan trọng vì phối cảnh. Vào những lúc khác, hạt cườm ở gần máy ảnh hơn hoặc xa hơn trục, chênh đến $R\sin\theta$. Hạt cườm ở gần trông lớn hơn, nên độ sâu của nó dưới tâm cũng trông lớn hơn. Với $\theta = 60^\circ$ trên vòng \qty{0.12}{m}, hạt cườm nằm dưới tâm \qty{0.060}{m} và cách mặt phẳng chứa trục đến \qty{0.104}{m}. Với điện thoại ở $D = \qty{1.0}{m}$, khung hình có hạt cườm ở gần nhất cho độ sâu lớn gấp 1,12 lần. Khi đó góc đo được là $56^\circ$. Ở xa nhất, góc đo được là $63^\circ$. Ở \qty{0.60}{m}, sai số tăng lên thành $53^\circ$ và $65^\circ$.

Trong khung hình mà vòng quay mặt về phía máy ảnh, hạt cườm nằm cùng mặt phẳng với trục và dây. Khi đó vòng là thước đo của chính nó: đường kính của nó trong ảnh là $2R$, nằm trong mặt phẳng của chuyển động. Điện thoại phải đặt ngang tầm tâm vòng. Nhìn từ trên hay từ dưới, đường tròn trông bẹt thành elip, và các độ cao co lại.

## Tốc độ góc và ma sát

Tốc độ góc cũng lấy từ đoạn phim. Một lá cờ bằng băng dính trên chuôi đi qua trước máy ảnh mỗi vòng một lần. Ở \qty{12}{rad/s} một vòng mất \qty{0.52}{s}, tức 15,7 khung hình ở 30 khung hình mỗi giây. Đếm số khung hình của mười vòng, khoảng 157 khung, thì sai số một khung hình dưới 1 phần trăm.

Hạt cườm thật chịu ma sát, và ma sát cho phép nó nằm yên ngoài chỗ trũng. Khi nằm yên trên vòng quay, trọng lực và chuyển động quay cùng đẩy nó dọc dây về phía đáy với $m(g\sin\theta - R\Omega^2\sin\theta\cos\theta)$. Lực đẩy này bằng không tại chỗ trũng. Dây ép lên nó với $m(g\cos\theta + R\Omega^2\sin^2\theta)$. Ma sát có thể giữ nó chống lại lực đẩy đó đến $\mu$ lần lực ép. Với $\mu = 0{,}1$ và $\Omega = \qty{10}{rad/s}$, hạt cườm có thể nằm yên ở bất cứ đâu từ đáy đến $48^\circ$, dù chỗ trũng ở $35^\circ$. Ở \qty{12}{rad/s} nó có thể nằm yên giữa $46^\circ$ và $63^\circ$, quanh chỗ trũng ở $55^\circ$, hoặc dưới $8^\circ$. Vậy hãy gõ nhẹ vào hộp sau mỗi lần đổi tốc độ góc. Những cú gõ lay hạt cườm ra, và nó lắng xuống gần đáy chỗ trũng hơn.

::: lab lab:noe-turning-hoop (Hạt cườm trên vòng quay) {kind=home kit=extras}
*Mục tiêu.* Quay phim một hạt cườm trên vòng do máy khoan quay, và đọc góc nằm yên của nó ở vài tốc độ góc. Kiểm tra $\cos\theta_\mathrm{b} = g/(R\Omega^2)$ cùng chỗ rẽ nhánh tại $\Omega_\mathrm{c}$.

*Dụng cụ.* Một móc áo bằng dây thép và một cái kìm. Một hạt cườm nhựa nhẹ trượt dễ trên dây. Một máy khoan không dây có cò chỉnh tốc độ. Một hộp nhựa trong suốt. Băng dính. Một điện thoại trên giá, một thước kẻ, và một máy tính có Tracker hoặc một trình phát xem từng khung hình.

*Các bước.*

1. Cắt móc áo và uốn thành một đường tròn bán kính khoảng \qty{0.12}{m}, với một chuôi thẳng dài \qty{5}{cm} ở trên cùng, dọc theo một đường kính. Xâu hạt cườm vào trước khi khép đường tròn ở chuôi.
2. Kẹp chuôi vào đầu khoan và kẹp máy khoan chúc xuống, sao cho vòng treo trong hộp với nửa dưới tự do. Đánh dấu chuôi bằng một lá cờ băng dính.
3. Đặt điện thoại ngang tầm tâm vòng, cách khoảng \qty{1}{m}, vuông góc với hộp. Đo đường kính vòng bằng thước.
4. Cho máy khoan chạy chậm, khoảng một vòng mỗi giây, và quay phim \qty{10}{s}. Rồi tăng tốc độ góc từng bước, lên đến khoảng ba vòng mỗi giây. Ở mỗi tốc độ góc, gõ vào hộp, chờ, rồi quay phim.
5. Với mỗi tốc độ góc, đếm số khung hình của mười vòng lá cờ, và tìm $\Omega$. Rồi chọn những khung hình mà vòng quay mặt về phía máy ảnh. Đọc độ sâu $z$ của hạt cườm dưới tâm, và đường kính vòng trong cùng khung hình, rồi tìm $\cos\theta = z/R$.
6. Vẽ $\cos\theta$ theo $1/\Omega^2$. Kẻ đường thẳng hệ số góc $g/R$ qua gốc, và đánh dấu $\cos\theta = 1$ cho hạt cườm ở đáy.

::: safety
Đóng hộp trước khi bật máy khoan, và không để ngón tay vào trong khi vòng đang quay. Đeo kính: hạt cườm hay một đầu dây lỏng có thể văng ra. Bắt đầu chậm.
:::
:::

## Điều cần chờ đợi

::: figure fig:noe-fork {fig=m3-04-fork width=1}
Dự đoán cho một vòng bán kính \qty{0.12}{m}, tính bằng máy. (a) Góc nằm yên theo tốc độ góc. Dưới $\Omega_\mathrm{c} = \qty{9.04}{rad/s}$ hạt cườm nằm ở đáy; trên đó góc tăng theo $\cos\theta_\mathrm{b} = g/(R\Omega^2)$. Dải tô màu là nơi ma sát với $\mu = 0{,}1$ có thể giữ nó. (b) Cùng đường đó dưới dạng $\cos\theta$ theo $1/\Omega^2$: một đường thẳng hệ số góc $g/R$ cho đến khi nó gặp $\cos\theta = 1$.
:::

Các điểm đo phải nằm theo đường cong của @fig:noe-fork. Ở \qty{10}{rad/s} góc là $35^\circ$, ở \qty{12}{rad/s} là $55^\circ$, ở \qty{15}{rad/s} là $69^\circ$, và ở \qty{20}{rad/s} là $78^\circ$. Trên đường thẳng của hình (b), một đường qua các điểm đo của bạn cho $g/R$. Với $R$ đã đo, nó cho $g$, và sai số 2 phần trăm của $\Omega$ gây sai số 4 phần trăm cho $g$.

Chỗ rẽ nhánh là phần khó thấy nhất. Gần $\Omega_\mathrm{c}$ chỗ trũng nông và rộng, và dải ma sát rộng nhất. Hạt cườm rời đáy muộn khi tốc độ góc tăng, và trở về muộn khi nó giảm. Nếu các điểm đo của bạn tạo thành một khúc cong trơn thay vì một góc nhọn, nguyên nhân là ma sát, không phải lí thuyết.

::: check chk:noe-lab
1. Vì sao bài thực hành đọc độ cao của hạt cườm mà không đọc khoảng cách của nó đến trục?
2. Điện thoại cách vòng \qty{0.60}{m}. Khung hình có hạt cườm ở gần nhất cho $53^\circ$ với góc thật $60^\circ$. Với điện thoại ở \qty{2}{m}, sai số sẽ lớn hơn hay nhỏ hơn?
3. Ở \qty{8}{rad/s} hạt cườm nằm ở $15^\circ$. Điều này có bác bỏ chỗ rẽ nhánh không?
:::
