---
title: Các hằng số tương quan
source: content/F2-measurement-and-uncertainty/07-correlation/06-cov-codata.md
source_hash: "8a9e6d61"
translator: agent
reviewed_by: ""
---

Hãy tra khối lượng proton, khối lượng electron, rồi tra tỉ số của chúng. Tỉ số được biết chính xác hơn cả hai khối lượng. Làm sao thương lại chắc chắn hơn chính hai số đem chia? Câu trả lời là sai số chung, ở quy mô lớn nhất trong vật lí. CODATA, nhóm công tác khuyến nghị giá trị các hằng số cơ bản, điều chỉnh tất cả chúng cùng lúc từ hàng trăm phép đo [@mohr2025]. Vì thế nhiều hằng số cùng xuất phát từ vài thí nghiệm, và độ bất định của chúng không độc lập. Do đó CODATA công bố hệ số tương quan cho mọi cặp. Bộ dữ liệu `codata-correlations` chứa 17 hằng số và 10 cặp như vậy, theo số liệu NIST cung cấp.

## Vì sao hai khối lượng có chung một sai số

Khối lượng electron trong các bảng số từ đâu mà có? Từ năm 2019, hằng số Planck $h$ và tốc độ ánh sáng $c$ là chính xác. Vì vậy khối lượng electron được tính từ hằng số Rydberg $R_\infty$ và hằng số cấu trúc tinh tế $\alpha$, theo $m_\mathrm{e} = 2hR_\infty/(c\,\alpha^2)$. $R_\infty$ được biết đến khoảng 1 phần $10^{12}$, nên hầu như không đáng kể. $\alpha$ được biết đến 1,5 phần $10^{10}$, và phép bình phương nhân đôi con số này trong $m_\mathrm{e}$, thành 3,07 phần $10^{10}$.

Proton đi theo electron. Bẫy Penning đo tỉ số hai khối lượng dưới dạng tỉ số tần số, chính xác hơn nhiều so với từng khối lượng. Khối lượng proton khi đó bằng khối lượng electron nhân với tỉ số này. Vậy sai số của $\alpha$ đi trọn vẹn vào cả hai khối lượng, giống hệ số tỉ lệ của thước dây trong @sec:cov-shared-error.

Giờ hãy chia. Tỉ số $m_\mathrm{p}/m_\mathrm{e}$ có các lũy thừa $1$ và $-1$, nên theo @eq:cov-power, tương quan dương mạnh sẽ triệt tiêu trong đó. Hiệu chuẩn của cân cũng đã triệt tiêu theo cách ấy trong @ex:cov-ratio.

::: example ex:cov-codata (Tỉ số khối lượng proton và electron)
`codata-correlations` cho $m_\mathrm{e} = 9{,}1093837139(28) \times 10^{-31}$ kg và $m_\mathrm{p} = 1{,}67262192595(52) \times 10^{-27}$ kg, với $r(m_\mathrm{e}, m_\mathrm{p}) = 0{,}99845$. Các chữ số trong ngoặc là độ bất định chuẩn ở các chữ số cuối. Tìm $u_\mathrm{r}(m_\mathrm{p}/m_\mathrm{e})$ có và không có tương quan.

*Ước lượng.* Mỗi khối lượng được biết đến khoảng 3 phần $10^{10}$. Với $r$ gần 1, tỉ số chỉ giữ lại phần không chung. Phần đó vào khoảng $\sqrt{2(1 - r)} = 0{,}056$ lần mỗi độ bất định, tức gần 2 phần $10^{11}$.

*Giải.* $u_\mathrm{r}(m_\mathrm{e}) = 28/91093837139 = 3{,}0738 \times 10^{-10}$ và $u_\mathrm{r}(m_\mathrm{p}) = 52/167262192595 = 3{,}1089 \times 10^{-10}$. Theo @eq:cov-power với các lũy thừa $-1$ và $1$, theo đơn vị $10^{-20}$,
$$ u_\mathrm{r}^2\Bigl( \frac{m_\mathrm{p}}{m_\mathrm{e}} \Bigr) = 3.0738^2 + 3.1089^2 - 2 \times 0.99845 \times 3.0738 \times 3.1089 = 0.03086 , $$
nên $u_\mathrm{r}(m_\mathrm{p}/m_\mathrm{e}) = 1{,}757 \times 10^{-11}$. Nếu coi hai khối lượng là độc lập thì sao? Ta sẽ được $\sqrt{3{,}0738^2 + 3{,}1089^2} \times 10^{-10} = 4{,}37 \times 10^{-10}$, lớn gấp 25 lần.

*Kiểm tra.* CODATA cho chính tỉ số là $m_\mathrm{p}/m_\mathrm{e} = 1836{,}152673426(32)$, với $u_\mathrm{r} = 32/1836152673426 = 1{,}74 \times 10^{-11}$. Hai giá trị khớp nhau đến 1 phần trăm, và chênh lệch nhỏ ấy có nguyên nhân. Kết quả của ta là hiệu nhỏ giữa hai số gần 19, nên việc làm tròn đầu vào lộ ra trong đó. Thêm nửa đơn vị vào số 28 của $m_\mathrm{e}$ là kết quả chuyển thành $1{,}748 \times 10^{-11}$. @fig:cov-codata vẽ cặp này.
:::

::: figure fig:cov-codata {fig=f2-07-codata width=1}
Các hằng số tương quan từ `codata-correlations`. (a) Elip của các sai số tương đối của $m_\mathrm{e}$ và $m_\mathrm{p}$, tính theo phần $10^{10}$, với $r = 0{,}99845$: một elip mảnh dọc theo đường chéo. Các đường nét đứt có $m_\mathrm{p}/m_\mathrm{e}$ không đổi chạy song song với nó, và elip cắt qua ít đường trong số đó. (b) Độ bất định chuẩn tương đối của bốn tỉ số hằng số, trên thang logarit, theo giá trị công bố (các cột) và theo giá trị nếu các hằng số độc lập (các vòng tròn rỗng): $m_\mathrm{p}/m_\mathrm{e}$, $m_\mathrm{n}/m_\mathrm{p}$, $A_\mathrm{r}(\mathrm{e})$ và $A_\mathrm{r}(\mathrm{p})$.
:::

## Hãy dùng giá trị công bố khi có

Chênh lệch 1 phần trăm ấy là lời cảnh báo. Khi $r$ gần $\pm 1$, công thức phải trừ hai số gần bằng nhau. Lúc đó cách làm tròn $r$ và các độ bất định đến vài chữ số sẽ quyết định đáp số. Lấy deuteron và proton, với $r = 0{,}99991$. Năm chữ số được công bố của $r$ cho $u_\mathrm{r}$ của tỉ số gấp ba lần giá trị CODATA công bố. Vậy hãy tính với toàn bộ ma trận khi có nó, và dùng giá trị công bố của tỉ số khi CODATA cho sẵn.

Cặp ít cực đoan hơn thì không có vấn đề này. Với neutron và proton, $r = 0{,}61281$. Công thức cho $u_\mathrm{r}(m_\mathrm{n}/m_\mathrm{p}) = 4{,}0 \times 10^{-10}$, đúng giá trị công bố đến hai chữ số, so với $5{,}95 \times 10^{-10}$ khi bỏ qua tương quan.

Hai hằng số có thể lệch về hai phía ngược nhau không? Có. $\alpha$ và $m_\mathrm{e}$ có $r = -0{,}99999$, vì $m_\mathrm{e}$ biến thiên như $1/\alpha^2$: sai số làm tăng $\alpha$ sẽ làm giảm $m_\mathrm{e}$. Lần này tích được lợi. $\alpha^2 m_\mathrm{e} = 2hR_\infty/c$ chỉ còn độ bất định của $R_\infty$.

::: check chk:cov-codata
1. Hai hằng số, mỗi hằng số được biết đến 4 phần $10^{10}$, với $r = 0{,}98$. Tìm $u_\mathrm{r}$ của tỉ số của chúng.
2. Vì sao một tương quan âm giữa $\alpha$ và $m_\mathrm{e}$ có ích trong tích $\alpha^2 m_\mathrm{e}$, trong khi một tương quan dương có ích trong tỉ số $m_\mathrm{p}/m_\mathrm{e}$?
:::
