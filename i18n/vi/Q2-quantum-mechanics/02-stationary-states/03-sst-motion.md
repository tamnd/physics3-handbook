---
title: Chuyển động từ những trạng thái đứng yên
source: content/Q2-quantum-mechanics/02-stationary-states/03-sst-motion.md
source_hash: "b111b7af"
translator: agent
reviewed_by: ""
---

Khởi đầu nào cũng là tổng của những trạng thái đứng yên. Bây giờ hãy để thời gian trôi. Hai thứ trong tổng ấy cư xử trái ngược nhau. Các năng lượng giữ nguyên, còn mật độ thì bắt đầu chuyển động.

## Phép đo năng lượng cho kết quả gì

Đo năng lượng của một electron trong chồng chất $\Psi = \sum_n c_n\psi_n e^{-iE_nt/\hbar}$. Có hai sự thật đã được thí nghiệm kiểm tra kĩ:

- Kết quả luôn là một trong các năng lượng $E_n$, không bao giờ là một giá trị ở giữa.
- Kết quả $E_n$ xuất hiện với xác suất $|c_n|^2$.

Đây vẫn là quy tắc Born. Với vị trí, xác suất đến từ bình phương của biên độ tại $x$. Với năng lượng, nó đến từ bình phương của biên độ của $\psi_n$. Ở đây ta kiểm tra được hai điều, và cả hai đều khớp. Các xác suất có tổng bằng 1, theo @eq:sst-total. Và một trạng thái chỉ có một số hạng, $c_n = 1$, thì lần nào cũng cho $E_n$, đúng như @eq:sst-sharp đòi hỏi. Chương 5 của tập này phát biểu quy tắc cho mọi đại lượng đo được.

Lấy nhiều electron ở cùng một trạng thái và tính trung bình các năng lượng của chúng. Mỗi $E_n$ được tính với xác suất của nó:
$$ \langle E \rangle = \sum_{n=1}^{\infty} |c_n|^2 E_n . $$ {#eq:sst-energy-mean}
Tích phân trong @eq:sst-mean-energy cho cùng con số ấy, vì tích của hai trạng thái khác nhau không góp gì. Trong công thức không có thời gian. Các đồng hồ quay, nhưng $|c_n e^{-iE_nt/\hbar}|^2 = |c_n|^2$. Vậy trong một thế năng không thay đổi, mỗi xác suất $|c_n|^2$ là hằng số, và năng lượng trung bình cũng thế. Trong cơ học lượng tử, định luật bảo toàn năng lượng trông như vậy.

Tổng với hai phần bằng nhau của hai trạng thái thấp nhất trong hộp $\qty{1}{nm}$ có năng lượng trung bình $(0{,}376 + 1{,}504)/2 = \qty{0.940}{eV}$. Không phép đo nào cho ra con số này. Một nửa số kết quả là $\qty{0.376}{eV}$, nửa kia là $\qty{1.504}{eV}$. Đó là câu trả lời cho câu hỏi thứ ba ở đầu chương.

Sau phép đo, electron có đúng năng lượng vừa tìm thấy. Hàm sóng của nó bây giờ là một trạng thái $\psi_n$ ấy, và chồng chất không còn nữa.

## Hai đồng hồ và một nhịp dao động

Bây giờ hãy để thời gian trôi, và nhìn mật độ. Lấy hai trạng thái thấp nhất với hai phần bằng nhau, $c_1 = c_2 = 1/\sqrt{2}$.

::: derivation der:sst-beat (Mật độ của hai trạng thái)
Hai đồng hồ quay nhanh chậm khác nhau. Lấy bình phương môđun của tổng, như với hai khe trong @eq:wfn-cross-term:
$$ |\Psi|^2 = \tfrac12\left|\psi_1 e^{-iE_1t/\hbar} + \psi_2 e^{-iE_2t/\hbar}\right|^2 . $$
Bình phương của từng số hạng cho một mật độ đứng yên, $\tfrac12\psi_1^2 + \tfrac12\psi_2^2$. Tích của hai số hạng chứa cả hai đồng hồ. Một trong hai được lấy liên hợp phức, nên chỉ còn lại hiệu của chúng:
$$ \tfrac12\psi_1\psi_2\left(e^{i(E_2 - E_1)t/\hbar} + e^{-i(E_2 - E_1)t/\hbar}\right) = \psi_1\psi_2\cos\frac{(E_2 - E_1)t}{\hbar} . $$
:::

Mật độ của hai trạng thái cùng nhau là
$$ |\Psi(x,t)|^2 = \tfrac12\psi_1^2 + \tfrac12\psi_2^2 + \psi_1\psi_2\cos\frac{(E_2 - E_1)\,t}{\hbar} . $$ {#eq:sst-beat}

Hãy đọc nó từ trái sang phải. Hai số hạng đầu đứng yên. Số hạng thứ ba lên xuống với chu kì
$$ T = \frac{h}{E_2 - E_1} . $$ {#eq:sst-period}

Dao động ấy trông thế nào? Tích $\psi_1\psi_2$ dương ở nửa trái của hộp và âm ở nửa phải (@fig:sst-products). Lúc $t = 0$, cosin bằng 1. Khi đó mật độ cao ở bên trái và thấp ở bên phải. Nửa chu kì sau, cosin bằng $-1$, và electron phần lớn ở bên phải. Sau trọn một chu kì, nó trở lại. @fig:sst-slosh vẽ nửa nhịp dao động.

::: figure fig:sst-slosh {fig=q2-02-slosh width=1 interactive=sst-sum}
Mật độ của tổng hai phần bằng nhau của hai trạng thái thấp nhất trong hộp, qua nửa chu kì. Nó chuyển từ bên trái sang bên phải của hộp. Trong nửa sau của chu kì, nó trở về theo đúng đường ấy.
:::

Đây là câu trả lời cho câu hỏi của chương. Mỗi trạng thái riêng lẻ có một đồng hồ, và không ai thấy được nó quay. Hai trạng thái cùng nhau thì có độ lệch giữa hai đồng hồ, và độ lệch này thấy được. Khi hai đồng hồ chỉ cùng hướng, hai sóng cộng với nhau ở bên trái và triệt tiêu nhau ở bên phải. Khi chúng chỉ hai hướng ngược nhau thì ngược lại. Chuyển động chính là giao thoa, lần này giữa hai năng lượng thay vì hai khe.

Bạn đã biết hiệu ứng này với âm thanh. Hai dây đàn lên gần đúng cùng một nốt cho phách, và số phách trong một giây là hiệu của hai tần số (@sec:cpl-beats).

::: example ex:sst-slosh (Dao động nhanh bao nhiêu?)
Một electron ở trạng thái của @fig:sst-slosh, trong hộp $\qty{1.00}{nm}$ của @ex:sst-nanobox. Tìm chu kì, đường đi của vị trí trung bình, và tốc độ lớn nhất của nó.

Hai mức cách nhau $E_2 - E_1 = 3E_1$, tức là $\qty{1.81e-19}{J}$ hay $\qty{1.128}{eV}$. Vậy
$$ T = \frac{h}{E_2 - E_1} = \qty{3.67e-15}{s} , $$
khoảng $\qty{3.7}{fs}$. Để tìm vị trí trung bình, nhân @eq:sst-beat với $x$ rồi lấy tích phân. Hai số hạng đầu cùng nhau cho $a/2$. Số hạng thứ ba cần tích phân của $x\psi_1\psi_2$, bằng $-16a/(9\pi^2)$. Vậy
$$ \langle x \rangle = \frac{a}{2} - \frac{16a}{9\pi^2}\cos\frac{2\pi t}{T} . $$
Vị trí trung bình lệch khỏi điểm giữa nhiều nhất $0{,}18a$, tức là $\qty{0.18}{nm}$, về mỗi phía (@fig:sst-mean). Với dao động có dạng này, tốc độ lớn nhất là $2\pi/T$ nhân với độ lệch lớn nhất:
$$ v_\mathrm{max} = \frac{2\pi}{T}\,\frac{16a}{9\pi^2} = \qty{3.1e5}{m/s} . $$
Một quả bóng có năng lượng $E_1$ có tốc độ gần bằng như thế, $\qty{3.6e5}{m/s}$.
:::

::: figure fig:sst-mean {fig=q2-02-mean width=0.8}
Vị trí trung bình trong hộp của @ex:sst-slosh qua hai chu kì. Đường đứt nét là điểm giữa của hộp. Vị trí trung bình không bao giờ đến được các vách ở 0 và $\qty{1}{nm}$.
:::

## Cùng tần số với ánh sáng

Hãy nhìn tần số của dao động này. Nó bằng $1/T = (E_2 - E_1)/h$. Đó là công thức của Bohr cho ánh sáng mà nguyên tử phát ra khi đi từ mức $E_2$ xuống mức $E_1$ (@sec:bhr-bohr-model). Ở đây, đó là tần số của ánh sáng có bước sóng $\qty{1.10}{\micro m}$.

Bohr đã phải giả định công thức ấy. Trong mô hình của ông, không có gì dao động với tần số đó, và điều này làm các nhà vật lí băn khoăn suốt nhiều năm. Bây giờ bạn thấy cái gì dao động. Electron mang điện tích, và trong chồng chất, điện tích của nó đi qua đi lại đúng $(E_2 - E_1)/h$ lần mỗi giây. Điện tích dao động thì phát ra ánh sáng có tần số của chính nó, như trong một ăng-ten. Trong một trạng thái dừng, mật độ điện tích đứng yên. Vì thế một nguyên tử ở trạng thái thấp nhất có thể tồn tại mãi mà không mất năng lượng.

Theo lập luận này, một trạng thái cao hơn cũng phải tồn tại mãi, miễn là nó là một trạng thái chứ không phải một tổng. Nguyên tử thật thì có rời khỏi các trạng thái cao, và khi đó chúng phát ra ánh sáng. Mảnh còn thiếu là: ánh sáng cũng là một hệ lượng tử. Chương 13 sẽ trở lại chuyện này.

## Tổng không phải là "hoặc cái này, hoặc cái kia"

Người ta hay nói rằng một electron trong chồng chất này "ở trạng thái 1 hoặc ở trạng thái 2, chỉ là ta không biết". Dao động vừa rồi cho thấy nói thế là sai.

Chuẩn bị một nghìn electron ở $\psi_1$ và một nghìn electron ở $\psi_2$, rồi trộn chúng với nhau. Phép đo năng lượng cho mỗi giá trị một nửa, đúng như với chồng chất. Nhưng mật độ của hỗn hợp là $\tfrac12\psi_1^2 + \tfrac12\psi_2^2$. Nó không có số hạng thứ ba, và nó đứng yên. Chồng chất thì chuyển động, hỗn hợp thì không. Chỉ đo năng lượng thì không phân biệt được hai trường hợp, nhưng đo vị trí của electron ở những thời điểm khác nhau thì phân biệt được.

## Nhiều trạng thái, và một lần trở về

Khi có nhiều hơn hai trạng thái, mỗi cặp góp một số hạng riêng, với độ lệch đồng hồ riêng. Mật độ khi đó là tổng của nhiều dao động. Một bó sóng hẹp gồm nhiều trạng thái chạy đến vách, bật lại, rồi chạy về, khá giống một quả bóng (@sec:wfn-newton). Nhưng bó sóng cũng rộng dần ra. Sau vài lần bật, nó lấp đầy hộp, và trong hình không còn gì giống một quả bóng nữa.

Bạn có thể nghĩ câu chuyện kết thúc ở đây. Trong hộp thì chưa. Các năng lượng là $n^2E_1$, tức là những bội nguyên của một năng lượng. Hãy đợi đến khi đồng hồ của trạng thái thấp nhất quay xong một vòng. Lúc đó đồng hồ số 2 đã quay đúng 4 vòng, số 3 quay 9 vòng, và cứ thế tiếp tục. Mọi đồng hồ lại chỉ đúng hướng như lúc đầu. Tổng lại đúng như lúc đầu, và bó sóng lấy lại hình dạng ban đầu của nó. Đó là **sự hồi sinh lượng tử**. Nó xảy ra tại thời điểm
$$ T_\mathrm{rev} = \frac{h}{E_1} = \frac{4ma^2}{\pi\hbar} . $$ {#eq:sst-revival}

@fig:sst-revival theo dõi một bó sóng từ lúc loe ra đến lúc trở về. Ở nửa thời gian ấy, đồng hồ của các trạng thái chẵn chỉ như lúc đầu, còn đồng hồ của các trạng thái lẻ chỉ hướng ngược lại. Kết quả là ảnh gương của khởi đầu, nằm ở phía bên kia của hộp. Ở một phần tư thời gian ấy, có hai bản sao nhỏ hơn, mỗi bên một bản. Bạn sẽ tính cả hai trường hợp trong @exr:sst-mirror.

::: figure fig:sst-revival {fig=q2-02-revival width=1}
Mật độ của một bó sóng hẹp trong hộp ở sáu thời điểm. Nó bắt đầu ở bên trái và chuyển động sang phải. (b) Nó đang đập vào vách. (c) Nó lấp đầy hộp. (d) Ở một phần tư thời gian hồi sinh, có hai bản sao. (e) Ở một nửa thời gian ấy, có một bó sóng, là ảnh gương của lúc đầu. (f) Khi đủ thời gian, khởi đầu trở lại.
:::

::: example ex:sst-revival-times (Hai thời gian hồi sinh)
Tìm thời gian hồi sinh của electron trong hộp $\qty{1}{nm}$, và của một hạt bụi $\qty{1e-15}{kg}$ có tâm di chuyển được trên một đoạn $\qty{1}{\micro m}$.

Với electron, đó là một vòng quay của đồng hồ chậm nhất, $\qty{11.0}{fs}$, theo @ex:sst-nanobox. Với hạt bụi, $m = \qty{1e-15}{kg}$ và $a = \qty{1.0e-6}{m}$,
$$ T_\mathrm{rev} = \frac{4ma^2}{\pi\hbar} = \qty{1.2e7}{s} , $$
tức là 140 ngày. Trong suốt thời gian ấy, không một phân tử không khí nào và không một hạt ánh sáng nào được đập vào hạt bụi. Vì thế chưa ai từng thấy một hạt bụi trở về.
:::

Trong nguyên tử thì người ta đã thấy sự trở về ấy. Năm 1990, John Yeazell, Mark Mallalieu và Carlos Stroud ở Rochester dùng một xung ánh sáng ngắn để đưa electron ngoài cùng của nguyên tử kali vào một chồng chất của nhiều mức cao [@yeazell1990]. Bó sóng chạy quanh nguyên tử, mất hình dạng, rồi tụ lại. Các mức của nguyên tử không phải là $n^2E_1$, nên lần trở về ấy không hoàn hảo. Trong hộp thì nó chính xác.

::: check chk:sst-motion
1. Một electron ở trạng thái $0{,}6\,\psi_1 + 0{,}8\,\psi_3$ trong hộp $\qty{1}{nm}$. Phép đo năng lượng có thể cho những kết quả nào, và trung bình là bao nhiêu?
2. Chu kì của mật độ trong trạng thái này dài bao nhiêu?
3. Bạn nhân $c_2$ trong trạng thái của @fig:sst-slosh với $-1$. Chuyển động thay đổi thế nào?
:::
