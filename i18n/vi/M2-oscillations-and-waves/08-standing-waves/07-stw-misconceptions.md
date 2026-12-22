---
title: Các quan niệm sai
source: content/M2-oscillations-and-waves/08-standing-waves/07-stw-misconceptions.md
source_hash: "97d166d7"
translator: agent:e1ch03
reviewed_by: ""
---

Mỗi khối dưới đây nêu một [ý sai]{.idx key="quan niệm sai!về sóng dừng"} hay gặp, giải thích vì sao nó có vẻ đúng, rồi trình bày cách hiểu đúng.

::: misconception mis:stw-no-energy (Sóng dừng không di chuyển, nên nó không chứa năng lượng)
*Quan niệm.* Một sóng chạy mang năng lượng dọc theo sợi dây, còn một sóng dừng đứng yên tại chỗ. Hình dạng của nó không chạy đi đâu cả, nên nó không có năng lượng, hoặc không có năng lượng nào làm được việc gì.

*Vì sao có vẻ đúng.* Không có đỉnh sóng nào chạy dọc sợi dây, và tính trung bình thì không có năng lượng nào chảy qua một điểm. Chữ "dừng" cũng gợi ý rằng không có gì xảy ra.

*Vật lí.* Mọi điểm giữa hai nút đều chuyển động, và một sợi dây chuyển động có động năng, một sợi dây bị uốn có thế năng. @der:stw-energy-loop của @sec:stw-energy cho thấy mỗi phần tư bước sóng chứa năng lượng không đổi $\mu\omega^2A^2\lambda/4$. Năng lượng có di chuyển, nhưng chỉ qua lại: từ các bụng đến các nút rồi quay về, hai lần trong mỗi chu kì, như @fig:stw-standing-energy cho thấy. Cái bằng không là dòng năng lượng trung bình qua một điểm. Năng lượng của một mode của sợi dây là @eq:stw-mode-energy. Một dây đàn guitar chứa vài milijun sau một lần gảy, và thân đàn biến nó thành âm thanh (@ex:stw-pluck-energy).
:::

::: misconception mis:stw-nodes-held (Các nút của một sợi dây là những điểm bị một thứ gì đó giữ yên)
*Quan niệm.* Một nút không chuyển động vì nó bị giữ, như hai đầu sợi dây bị giữ. Có một thứ gì đó ghim sợi dây lại ở nút.

*Vì sao có vẻ đúng.* Hai đầu của một sợi dây là nút, và chúng bị giữ. Một nút ở giữa trông giống hệt một đầu dây, và phần dây quanh nó dao động như thể treo vào nó.

*Vật lí.* Không có gì giữ một nút ở giữa. Hai sóng chạy của @eq:stw-standing triệt tiêu nhau ở đó tại mọi thời điểm, nên sợi dây không chuyển động ở đó. Lực kéo của sợi dây ở hai phía của một nút có cùng độ lớn và ngược chiều, nên hợp lực lên sợi dây tại nút bằng không. Mỗi nút là nút của một mode, không phải của cả sợi dây. Một sợi dây được gảy chuyển động theo nhiều mode cùng lúc, và không có điểm nào giữa hai đầu đứng yên, như @fig:stw-pluck-motion cho thấy. Một ngón tay có thể tạo ra một nút, như với một họa âm tự nhiên trong @sec:stw-frets. Khi đó nó chặn mọi mode lẽ ra chuyển động tại ngón tay, như @fig:stw-natural cho thấy.
:::

::: misconception mis:stw-tube-same-note (Một ống kín và một ống hở cùng chiều dài cho cùng một nốt)
*Quan niệm.* Nốt của một ống phụ thuộc vào chiều dài của nó. Hai ống cùng chiều dài cho cùng một nốt, dù đầu ống hở hay kín.

*Vì sao có vẻ đúng.* Với một sợi dây, chiều dài đúng là quyết định nốt, và hai đầu sợi dây giống nhau. Một cái ống trông như nhau dù đầu của nó có bị bịt hay không.

*Vật lí.* Đầu ống quyết định loại nút. Một đầu hở là một bụng của độ dịch chuyển, và một đầu kín là một nút của nó. Vì thế ống hở chứa các nửa bước sóng, theo @eq:stw-open-tube, còn ống kín chứa một số lẻ phần tư bước sóng, theo @eq:stw-closed-tube. Ống kín thấp hơn một quãng tám và chỉ có các họa âm lẻ. @fig:stw-flute-clarinet so sánh một cây sáo và một [kèn clarinet]{.idx} cùng chiều dài. Trong @lab:stw-string-tube nước bịt kín ống. Chiều dài kêu to đầu tiên là một phần tư bước sóng trừ đi phần hiệu chỉnh đầu ống, không phải một nửa bước sóng.
:::

::: misconception mis:stw-body-harmonics (Các họa âm của một dây đàn guitar do thân đàn tạo ra)
*Quan niệm.* Một sợi dây cho một tần số thuần. Thân gỗ của đàn guitar cộng hưởng ở các tần số khác, và đó là các họa âm mà ta nghe thấy.

*Vì sao có vẻ đúng.* Một sợi dây riêng lẻ thì nhỏ tiếng, và phần lớn âm thanh do thân đàn phát ra. Hai cây đàn với cùng bộ dây nghe khác nhau, nên có vẻ như thân đàn tạo ra âm sắc.

*Vật lí.* Các họa âm là các mode của chính sợi dây. Một sợi dây có hai đầu cố định có các tần số $f_n = nf_1$ của @eq:stw-string-frequencies, và một lần gảy khởi động nhiều mode trong số đó, với các biên độ của @eq:stw-pluck-coefficients. Bộ thu âm (pickup) của một đàn guitar điện chỉ cảm nhận sợi dây, và nó vẫn cho các họa âm. Sợi dây của @lab:stw-string-tube hoàn toàn không có thân đàn, và nó dao động theo sáu mode ở $f_n = nf_1$. Thân đàn bức xạ các mode của sợi dây. Nó bức xạ mode này tốt hơn mode khác, nên nó thay đổi tỉ phần của các họa âm, nhưng nó không tạo ra chúng.
:::

::: misconception mis:stw-gibbs-vanishes (Đủ nhiều số hạng của một chuỗi Fourier sẽ xóa chỗ vọt lố ở một bước nhảy)
*Quan niệm.* Một chuỗi Fourier hội tụ, nên với đủ nhiều số hạng, [tổng riêng]{.idx key="chuỗi Fourier!tổng riêng"} của nó khớp với hình dạng ở mọi nơi. Chỗ vọt lố gần một bước nhảy là một sai số mà thêm số hạng sẽ làm nhỏ tùy ý.

*Vì sao có vẻ đúng.* Ở xa bước nhảy, các tổng riêng quả thật tiến về hình dạng, và sai số tại mỗi điểm cố định quả thật tiến về không. Nhiều số hạng hơn thường có nghĩa là một tổng tốt hơn.

*Vật lí.* Gần một bước nhảy, tổng riêng vọt lố khoảng 9 phần trăm của bước nhảy, với bất kì số số hạng nào. Như @fig:stw-gibbs-zoom cho thấy, nhiều số hạng hơn làm chỗ vọt lố hẹp hơn và dời nó lại gần bước nhảy, nhưng không làm nó thấp hơn. Đây là hiện tượng Gibbs của @sec:stw-gibbs. Chuỗi vẫn hội tụ tại mỗi điểm, vì đỉnh vọt lố dời qua mọi điểm cố định. [Sai số bình phương trung bình]{.idx key="sai số!bình phương trung bình"} cũng tiến về không, vì chỗ vọt lố trở nên hẹp. Một hình dạng không có bước nhảy, như một lần gảy, không có vọt lố (@sec:stw-convergence).
:::
